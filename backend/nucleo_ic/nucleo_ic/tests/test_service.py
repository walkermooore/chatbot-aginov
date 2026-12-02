import csv
import os
import tempfile
import unittest
from dataclasses import replace
from datetime import date
from pathlib import Path

from nucleo_ic.service import Item, answer, load_faq, normalize, process_file

TODAY = date(2026, 12, 2)
# Fixture artificial: não é conteúdo aprovado pela AGINOV.
FIXTURE = Item(
    id="TEST-01", category="teste", question="Qual é o código de teste?",
    variations=("Informe o código de teste",), answer="Resposta sintética: ALFA.",
    answer_type="informacao", source_id="TEST-SOURCE",
    source_title="Referência de teste (sintética)", source_url="https://aginov.unemat.br/",
    source_class="C", status="approved", reviewed_at="2026-12-01",
    reviewed_by="TESTE AUTOMATIZADO", valid_until="2026-12-31",
)

def run(q, *items, category=None):
    return answer(q, items, today=TODAY, category=category)

class TestCore(unittest.TestCase):
    def test_normalization(self):
        self.assertEqual(normalize(" QUAL  É O CÓDIGO? "), "qual e o codigo")
        self.assertNotEqual(normalize("não autorizado"), normalize("autorizado"))

    def test_positive_canonical(self):
        result = run("Qual é o código de teste?", FIXTURE)
        self.assertEqual(result.kind, "answer")
        self.assertEqual(result.message, FIXTURE.answer)
        self.assertEqual(result.source_url, FIXTURE.source_url)

    def test_positive_variation(self):
        self.assertEqual(run("  INFORME O CODIGO DE TESTE  ", FIXTURE).item_id, FIXTURE.id)

    def test_unknown(self):
        self.assertEqual(run("Qual o clima?", FIXTURE).reason, "low_confidence")

    def test_negation_no_match(self):
        self.assertEqual(run("Não informe o código de teste", FIXTURE).kind, "fallback")

    def test_ambiguous(self):
        self.assertEqual(run(FIXTURE.question, FIXTURE, replace(FIXTURE, id="TEST-02")).reason, "ambiguous")

    def test_multiple_variants_same_item(self):
        item = replace(FIXTURE, variations=(FIXTURE.question, FIXTURE.question.upper()))
        self.assertEqual(run(FIXTURE.question, item).kind, "answer")

    def test_ineligible_statuses(self):
        for status in ("draft", "expired", "archived", ""):
            with self.subTest(status=status):
                self.assertEqual(run(FIXTURE.question, replace(FIXTURE, status=status)).kind, "fallback")

    def test_missing_review_fields(self):
        for field in ("reviewed_at", "reviewed_by", "valid_until", "source_title"):
            with self.subTest(field=field):
                self.assertEqual(run(FIXTURE.question, replace(FIXTURE, **{field:""})).kind, "fallback")

    def test_expiry_and_future_review(self):
        for item in (replace(FIXTURE, valid_until="2026-12-01"),
                     replace(FIXTURE, reviewed_at="2026-12-03")):
            self.assertEqual(run(FIXTURE.question, item).kind, "fallback")

    def test_invalid_sources(self):
        for url in ("http://aginov.unemat.br/", "https://unemat.br.example.com/",
                    "https://user@unemat.br/", "https://unemat.br:9999/"):
            with self.subTest(url=url):
                self.assertEqual(run(FIXTURE.question, replace(FIXTURE, source_url=url)).kind, "fallback")

    def test_referral_pending(self):
        self.assertEqual(run(FIXTURE.question, replace(FIXTURE, answer_type="encaminhamento")).kind, "fallback")

    def test_excluded_source(self):
        self.assertEqual(run(FIXTURE.question, replace(FIXTURE, source_class="X")).kind, "fallback")

    def test_input_validation(self):
        for q in ("", " ", "?", None, 123, "a"*301):
            with self.subTest(q=type(q)):
                self.assertEqual(run(q, FIXTURE).reason, "invalid_input")

    def test_privacy(self):
        for q in ("Meu email é exemplo@example.invalid", "CPF de teste", "minha senha"):
            with self.subTest(q=q):
                result = run(q, FIXTURE)
                self.assertEqual(result.reason, "privacy_reformulation")
                self.assertNotIn(q, str(result.public()))

    def test_category_filter(self):
        other = replace(FIXTURE, id="TEST-02", category="outra")
        self.assertEqual(run(FIXTURE.question, FIXTURE, other, category="teste").item_id, FIXTURE.id)
        self.assertEqual(run(FIXTURE.question, FIXTURE, category="inexistente").reason, "invalid_input")

    def test_deterministic(self):
        self.assertEqual(run(FIXTURE.question, FIXTURE), run(FIXTURE.question, FIXTURE))

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as d:
            result = process_file("teste", Path(d)/"absent.csv", today=TODAY)
            self.assertEqual(result.reason, "technical_error")
            self.assertNotIn("absent.csv", str(result.public()))

    def test_invalid_csv(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"bad.csv"
            p.write_text("id,question\n1,teste\n", encoding="utf-8")
            self.assertEqual(process_file("teste", p, today=TODAY).kind, "error")

    def test_public_output_omits_diagnostic(self):
        self.assertNotIn("reason", run(FIXTURE.question, FIXTURE).public())

    def test_original_faq_all_drafts(self):
        path = os.environ.get("AGINOV_FAQ_PATH")
        if not path:
            self.skipTest("Defina AGINOV_FAQ_PATH para testar a FAQ original.")
        items = load_faq(path)
        self.assertEqual(len(items), 24)
        self.assertTrue(all(i.status == "draft" for i in items))
        for item in items:
            with self.subTest(id=item.id):
                for q in (item.question, *item.variations):
                    result = run(q, *items)
                    self.assertNotEqual(result.kind, "answer")
                    self.assertIsNone(result.item_id)

if __name__ == "__main__":
    unittest.main()
