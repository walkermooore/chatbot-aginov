
import csv
import json
import tempfile

from pathlib import Path
from io import StringIO

from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase

from chatbot.models import (
    Categoria,
    FonteInstitucional,
    ItemConhecimento,
    VariacaoPergunta,
)


COLUMNS = [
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
]


def make_row(faq_id="FAQ-TEST-01"):
    return {
        "id": faq_id,
        "intent_id": "Q-TEST-01",
        "category": "institucional",
        "category_label": "Institucional",
        "question": "O que é a AGINOV?",
        "variations": json.dumps([
            "O que significa AGINOV?",
            "Qual é a agência de inovação?"
        ], ensure_ascii=False),
        "keywords": json.dumps(["aginov", "inovação"]),
        "answer": "A AGINOV é a Agência de Inovação da UNEMAT.",
        "answer_type": "informacao",
        "source_id": "FI-TEST-01",
        "source_title": "Página institucional",
        "source_url": "https://aginov.unemat.br/sobre",
        "source_locator": "Sobre",
        "source_class": "C",
        "accessed_at": "2026-12-02",
        "additional_sources": "[]",
        "status": "draft",
        "reviewed_at": "",
        "reviewed_by": "",
        "valid_until": "",
        "requirement_ids": json.dumps(["RF02", "RF07"]),
        "notes": "Registro de teste.",
        "dataset_version": "0.1",
    }


class ImportacaoFAQTests(TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.csv_path = Path(self.temp_dir.name) / "faq_teste.csv"

    def write_csv(self, rows, columns=COLUMNS):
        with self.csv_path.open(
            "w",
            encoding="utf-8-sig",
            newline=""
        ) as file:
            writer = csv.DictWriter(
                file,
                fieldnames=columns
            )
            writer.writeheader()

            for row in rows:
                writer.writerow(row)

    def importar(self):
        call_command(
            "importar_faq",
            str(self.csv_path),
            stdout=StringIO()
        )

    def test_CT_IMP_01_importacao_registros_validos(self):
        self.write_csv([
            make_row("FAQ-TEST-01"),
            make_row("FAQ-TEST-02"),
        ])

        self.importar()

        self.assertEqual(ItemConhecimento.objects.count(), 2)

    def test_CT_IMP_02_preservacao_identificadores(self):
        self.write_csv([
            make_row("FAQ-TEST-01"),
            make_row("FAQ-TEST-02"),
        ])

        self.importar()

        ids = set(
            ItemConhecimento.objects.values_list(
                "id", flat=True
            )
        )

        self.assertEqual(
            ids,
            {"FAQ-TEST-01", "FAQ-TEST-02"}
        )

    def test_CT_IMP_03_preservacao_status_draft(self):
        self.write_csv([
            make_row("FAQ-TEST-01"),
            make_row("FAQ-TEST-02"),
        ])

        self.importar()

        self.assertEqual(
            ItemConhecimento.objects.filter(
                status="draft"
            ).count(),
            2
        )

    def test_CT_IMP_04_preservacao_variacoes(self):
        self.write_csv([
            make_row("FAQ-TEST-01"),
        ])

        self.importar()

        item = ItemConhecimento.objects.get(
            pk="FAQ-TEST-01"
        )

        variacoes = list(
            item.variacoes.values_list(
                "texto", flat=True
            )
        )

        self.assertEqual(len(variacoes), 2)
        self.assertIn(
            "O que significa AGINOV?",
            variacoes
        )

    def test_CT_IMP_05_preservacao_fontes(self):
        self.write_csv([
            make_row("FAQ-TEST-01"),
        ])

        self.importar()

        item = ItemConhecimento.objects.get(
            pk="FAQ-TEST-01"
        )

        self.assertEqual(
            item.fonte.codigo,
            "FI-TEST-01"
        )

        self.assertEqual(
            item.fonte.titulo,
            "Página institucional"
        )

        self.assertEqual(
            item.fonte.url,
            "https://aginov.unemat.br/sobre"
        )

    def test_CT_IMP_06_reimportacao_sem_duplicacao(self):
        self.write_csv([
            make_row("FAQ-TEST-01"),
        ])

        self.importar()
        self.importar()

        self.assertEqual(
            ItemConhecimento.objects.count(),
            1
        )

        self.assertEqual(
            VariacaoPergunta.objects.count(),
            2
        )

    def test_CT_IMP_07_rejeicao_csv_invalido(self):
        self.write_csv(
            [{"id": "FAQ-TEST-01"}],
            columns=["id", "question"]
        )

        with self.assertRaises(CommandError):
            self.importar()

        self.assertEqual(
            ItemConhecimento.objects.count(),
            0
        )

    def test_CT_IMP_08_rollback_em_erro(self):
        valid_row = make_row("FAQ-TEST-01")

        invalid_row = make_row("FAQ-TEST-02")
        invalid_row["variations"] = "{json inválido"

        self.write_csv([
            valid_row,
            invalid_row,
        ])

        with self.assertRaises(CommandError):
            self.importar()

        self.assertEqual(
            ItemConhecimento.objects.count(),
            0
        )

        self.assertEqual(
            Categoria.objects.count(),
            0
        )

        self.assertEqual(
            FonteInstitucional.objects.count(),
            0
        )

        self.assertEqual(
            VariacaoPergunta.objects.count(),
            0
        )

