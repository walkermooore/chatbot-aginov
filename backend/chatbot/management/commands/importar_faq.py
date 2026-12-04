
import csv
import json

from datetime import date
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from chatbot.models import (
    Categoria,
    FonteInstitucional,
    ItemConhecimento,
    VariacaoPergunta,
)


REQUIRED_COLUMNS = {
    "id",
    "intent_id",
    "category",
    "category_label",
    "question",
    "variations",
    "keywords",
    "answer",
    "answer_type",
    "source_id",
    "source_title",
    "source_url",
    "source_locator",
    "source_class",
    "accessed_at",
    "additional_sources",
    "status",
    "reviewed_at",
    "reviewed_by",
    "valid_until",
    "requirement_ids",
    "notes",
    "dataset_version",
}


def parse_json_list(value, field, line):
    try:
        result = json.loads(value or "[]")
    except json.JSONDecodeError as exc:
        raise CommandError(
            f"Linha {line}: JSON inválido em {field}."
        ) from exc

    if not isinstance(result, list):
        raise CommandError(
            f"Linha {line}: {field} deve ser uma lista JSON."
        )

    return result


def parse_date(value, field, line):
    if not value:
        return None

    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise CommandError(
            f"Linha {line}: data inválida em {field}: {value}"
        ) from exc


class Command(BaseCommand):
    help = "Importa os registros da FAQ.csv para o banco Django."

    def add_arguments(self, parser):
        parser.add_argument(
            "arquivo",
            type=str,
            help="Caminho do arquivo FAQ.csv"
        )

        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Valida a importação sem persistir alterações."
        )

    def handle(self, *args, **options):
        arquivo = Path(options["arquivo"])

        if not arquivo.is_file():
            raise CommandError(
                f"Arquivo não encontrado: {arquivo}"
            )

        imported = 0
        seen_ids = set()

        with transaction.atomic():
            with arquivo.open(
                "r",
                encoding="utf-8-sig",
                newline=""
            ) as csv_file:

                reader = csv.DictReader(csv_file)

                if not reader.fieldnames:
                    raise CommandError("CSV sem cabeçalho.")

                missing = REQUIRED_COLUMNS - set(reader.fieldnames)

                if missing:
                    raise CommandError(
                        "Colunas obrigatórias ausentes: "
                        + ", ".join(sorted(missing))
                    )

                for line, row in enumerate(reader, start=2):
                    try:
                        faq_id = row["id"].strip()

                        if not faq_id or faq_id in seen_ids:
                            raise CommandError(
                                "Identificador vazio ou duplicado."
                            )

                        seen_ids.add(faq_id)

                        variations = parse_json_list(
                            row["variations"], "variations", line
                        )

                        keywords = parse_json_list(
                            row["keywords"], "keywords", line
                        )

                        additional_sources = parse_json_list(
                            row["additional_sources"],
                            "additional_sources",
                            line
                        )

                        requirement_ids = parse_json_list(
                            row["requirement_ids"],
                            "requirement_ids",
                            line
                        )

                        if not all(isinstance(v, str) for v in variations):
                            raise CommandError(
                                "Todas as variações devem ser textos."
                            )

                        if not all(isinstance(v, str) for v in keywords):
                            raise CommandError(
                                "Todas as palavras-chave devem ser textos."
                            )

                        if not all(isinstance(v, str) for v in requirement_ids):
                            raise CommandError(
                                "Os requisitos devem ser textos."
                            )

                        if not all(isinstance(v, dict) for v in additional_sources):
                            raise CommandError(
                                "As fontes adicionais devem ser objetos JSON."
                            )

                        if row["status"] not in dict(
                            ItemConhecimento.STATUS_CHOICES
                        ):
                            raise CommandError(
                                f"Status inválido: {row['status']}"
                            )

                        category, _ = Categoria.objects.update_or_create(
                            codigo=row["category"].strip(),
                            defaults={
                                "rotulo": row["category_label"].strip()
                            }
                        )

                        source, _ = FonteInstitucional.objects.update_or_create(
                            codigo=row["source_id"].strip(),
                            defaults={
                                "titulo": row["source_title"].strip(),
                                "url": row["source_url"].strip(),
                                "classe": row["source_class"].strip(),
                            }
                        )

                        item, _ = ItemConhecimento.objects.update_or_create(
                            id=faq_id,
                            defaults={
                                "intent_id": row["intent_id"].strip(),
                                "categoria": category,
                                "pergunta": row["question"].strip(),
                                "palavras_chave": keywords,
                                "resposta": row["answer"].strip(),
                                "tipo_resposta": row["answer_type"].strip(),
                                "fonte": source,
                                "source_locator": row["source_locator"].strip(),
                                "accessed_at": parse_date(
                                    row["accessed_at"],
                                    "accessed_at",
                                    line
                                ),
                                "fontes_adicionais": additional_sources,
                                "status": row["status"].strip(),
                                "reviewed_at": parse_date(
                                    row["reviewed_at"],
                                    "reviewed_at",
                                    line
                                ),
                                "reviewed_by": row["reviewed_by"].strip(),
                                "valid_until": parse_date(
                                    row["valid_until"],
                                    "valid_until",
                                    line
                                ),
                                "requirement_ids": requirement_ids,
                                "notes": row["notes"].strip(),
                                "dataset_version": row["dataset_version"].strip(),
                            }
                        )

                        item.variacoes.all().delete()

                        VariacaoPergunta.objects.bulk_create([
                            VariacaoPergunta(
                                item=item,
                                texto=variation,
                                ordem=index
                            )
                            for index, variation in enumerate(variations)
                        ])

                        imported += 1

                    except (ValueError, TypeError, KeyError) as exc:
                        raise CommandError(
                            f"Erro na linha {line}: {exc}"
                        ) from exc

            if options["dry_run"]:
                transaction.set_rollback(True)

        if options["dry_run"]:
            self.stdout.write(
                self.style.WARNING(
                    f"Simulação concluída: {imported} registros validados. "
                    "Nenhuma alteração foi persistida."
                )
            )
        else:
            self.stdout.write(
                self.style.SUCCESS(
                    f"Importação concluída: {imported} registros processados."
                )
            )
