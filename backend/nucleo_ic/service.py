"""Correspondência exata normalizada, versão experimental 0.1.

Sem persistência de perguntas, chamadas externas ou publicação institucional.
"""
from __future__ import annotations

import csv
import json
import re
import unicodedata
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

MAX_LENGTH = 300  # proposta para demonstração local
FALLBACK = ("Não encontrei uma orientação segura para essa pergunta. "
            "Reformule a dúvida. O canal de atendimento ainda não foi validado neste protótipo.")
ERROR = "Serviço temporariamente indisponível. Tente novamente mais tarde."
PRIVACY = "Reformule sua pergunta sem incluir dados pessoais ou informações confidenciais."
INVALID = "Digite uma pergunta válida para continuar."
REQUIRED = {
    "id", "category", "question", "variations", "answer", "answer_type",
    "source_id", "source_title", "source_url", "source_class", "status",
    "reviewed_at", "reviewed_by", "valid_until",
}


def normalize(value: str) -> str:
    """Normaliza caixa, acentos, espaços e interrogações finais; preserva negação."""
    value = unicodedata.normalize("NFD", value.casefold())
    value = "".join(c for c in value if unicodedata.category(c) != "Mn")
    return " ".join(value.strip().rstrip("?").strip().split())


def personal_data_warning(text: str) -> bool:
    """Heurísticas limitadas, não garantem detecção de dados pessoais."""
    return bool(
        re.search(r"[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}", text)
        or re.search(r"\b\d{3}[. ]?\d{3}[. ]?\d{3}[- ]?\d{2}\b", text)
        or re.search(r"\b(?:\+?55\s*)?\(?\d{2}\)?\s*\d{4,5}[- ]?\d{4}\b", text)
        or re.search(r"\b(?:cpf|rg|senha|conta bancaria|cartao de credito)\b", normalize(text))
    )


def institutional_url(value: str) -> bool:
    """Validação sintática; não verifica vigência ou aprovação da página."""
    try:
        u = urlsplit(value)
        return (u.scheme == "https" and u.hostname in {"aginov.unemat.br", "unemat.br"}
                and u.username is None and u.password is None and u.port in (None, 443)
                and not any(c.isspace() for c in value))
    except (ValueError, AttributeError):
        return False


@dataclass(frozen=True)
class Item:
    id: str
    category: str
    question: str
    variations: tuple[str, ...]
    answer: str
    answer_type: str
    source_id: str
    source_title: str
    source_url: str
    source_class: str
    status: str
    reviewed_at: str
    reviewed_by: str
    valid_until: str

    def eligible(self, today: date) -> bool:
        # Política provisória conservadora: validade explícita obrigatória.
        # Encaminhamentos ficam bloqueados até haver destino validado.
        if (self.status != "approved" or self.source_class != "C"
                or self.answer_type != "informacao"
                or not all(v.strip() for v in (self.id, self.category, self.question,
                    self.answer, self.source_id, self.source_title, self.reviewed_by))
                or not institutional_url(self.source_url)):
            return False
        try:
            reviewed = date.fromisoformat(self.reviewed_at)
            expires = date.fromisoformat(self.valid_until)
            return reviewed <= today <= expires
        except ValueError:
            return False


@dataclass(frozen=True)
class Result:
    kind: str
    reason: str  # diagnóstico técnico; não exibir ao visitante
    message: str
    item_id: str | None = None
    source_title: str | None = None
    source_url: str | None = None
    reviewed_at: str | None = None

    def public(self) -> dict:
        return {"kind": self.kind, "message": self.message, "item_id": self.item_id,
                "source_title": self.source_title, "source_url": self.source_url,
                "reviewed_at": self.reviewed_at}


def load_faq(path: str | Path) -> tuple[Item, ...]:
    """Lê a estrutura original de FAQ.csv; falha fechada em arquivo inválido."""
    items = []
    seen = set()
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or not REQUIRED.issubset(reader.fieldnames):
            raise ValueError("Colunas obrigatórias ausentes")
        for row in reader:
            if any(not isinstance(row.get(k), str) for k in REQUIRED) or None in row:
                raise ValueError("Linha incompleta ou malformada")
            variants = json.loads(row["variations"])
            if not isinstance(variants, list) or not all(isinstance(v, str) for v in variants):
                raise ValueError("Variações inválidas")
            if not row["id"].strip() or row["id"] in seen:
                raise ValueError("Identificador ausente ou duplicado")
            seen.add(row["id"])
            values = {k: row[k] for k in REQUIRED if k != "variations"}
            items.append(Item(**values, variations=tuple(variants)))
    return tuple(items)


def answer(question: object, items: tuple[Item, ...], *, today: date,
           category: str | None = None) -> Result:
    if (not isinstance(question, str) or not question.strip() or len(question) > MAX_LENGTH
            or (category is not None and
                (not isinstance(category, str) or category not in {i.category for i in items}))):
        return Result("validation", "invalid_input", INVALID)
    if personal_data_warning(question):
        return Result("validation", "privacy_reformulation", PRIVACY)
    query = normalize(question)
    if not query:
        return Result("validation", "invalid_input", INVALID)
    eligible = [i for i in items if i.eligible(today) and
                (category is None or i.category == category)]
    if not eligible:
        return Result("fallback", "no_eligible_candidate", FALLBACK)
    matches = [i for i in eligible if query in
               {normalize(i.question), *(normalize(v) for v in i.variations)}]
    if not matches:
        return Result("fallback", "low_confidence", FALLBACK)
    if len(matches) != 1:
        return Result("fallback", "ambiguous", FALLBACK)
    item = matches[0]
    return Result("answer", "matched", item.answer, item.id, item.source_title,
                  item.source_url, item.reviewed_at)


def process_file(question: object, path: str | Path, *, today: date,
                 category: str | None = None) -> Result:
    try:
        return answer(question, load_faq(path), today=today, category=category)
    except (OSError, ValueError, TypeError):
        return Result("error", "technical_error", ERROR)
