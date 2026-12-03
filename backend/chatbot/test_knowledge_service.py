import json
from unittest.mock import patch
from datetime import date

from django.test import TestCase

from chatbot.models import (
    Categoria,
    FonteInstitucional,
    ItemConhecimento,
    VariacaoPergunta,
)

from chatbot.knowledge_service import (
    load_knowledge_items,
    process_database,
)


class KnowledgeServiceTests(TestCase):

    def setUp(self):
        self.today = date(2026, 12, 3)

        self.category = Categoria.objects.create(
            codigo="institucional",
            rotulo="Institucional"
        )

        self.source = FonteInstitucional.objects.create(
            codigo="FI-TESTE",
            titulo="Fonte institucional de teste",
            url="https://aginov.unemat.br/sobre",
            classe="C"
        )

    def create_item(
        self,
        status="approved",
        valid_until=date(2027, 12, 31)
    ):
        item = ItemConhecimento.objects.create(
            id="FAQ-TESTE",
            intent_id="Q-TESTE",
            categoria=self.category,
            pergunta="O que é a AGINOV?",
            palavras_chave=["aginov"],
            resposta="A AGINOV é a Agência de Inovação da UNEMAT.",
            tipo_resposta="informacao",
            fonte=self.source,
            status=status,
            reviewed_at=date(2026, 12, 1),
            reviewed_by="Revisor de teste",
            valid_until=valid_until
        )

        VariacaoPergunta.objects.create(
            item=item,
            texto="O que significa AGINOV?",
            ordem=0
        )

        return item

    def test_consulta_registro_aprovado(self):
        self.create_item()

        result = process_database(
            "O que é a AGINOV?",
            today=self.today
        )

        self.assertEqual(result.kind, "answer")
        self.assertEqual(result.item_id, "FAQ-TESTE")

    def test_registro_draft_nao_responde(self):
        self.create_item(status="draft")

        result = process_database(
            "O que é a AGINOV?",
            today=self.today
        )

        self.assertEqual(result.kind, "fallback")

    def test_registro_expirado_nao_responde(self):
        self.create_item(
            status="approved",
            valid_until=date(2026, 12, 2)
        )

        result = process_database(
            "O que é a AGINOV?",
            today=self.today
        )

        self.assertEqual(result.kind, "fallback")

    def test_carregamento_preserva_variacoes(self):
        self.create_item()

        items = load_knowledge_items()

        self.assertEqual(len(items), 1)

        self.assertIn(
            "O que significa AGINOV?",
            items[0].variations
        )

    def test_api_consulta_banco_de_dados(self):
        item = self.create_item()
        item.resposta = "Resposta sintetica de teste ORM."
        item.save(update_fields=["resposta"])

        with patch(
            "chatbot.views.timezone.localdate",
            return_value=self.today
        ):
            response = self.client.post(
                "/api/v1/messages/",
                data=json.dumps({
                    "question": item.pergunta
                }),
                content_type="application/json"
            )

        self.assertEqual(response.status_code, 200)

        result = response.json()

        self.assertEqual(result["kind"], "answer")
        self.assertEqual(result["item_id"], item.id)
        self.assertEqual(result["message"], item.resposta)
        self.assertNotIn("reason", result)    
