
import json
from datetime import date

from django.test import TestCase

from chatbot.models import DemandaNaoAtendida
from chatbot.demand_service import registrar_fallback
from nucleo_ic.service import Result


class DemandServiceTests(TestCase):

    def setUp(self):
        self.today = date(2026, 12, 3)

    def test_registrar_fallback(self):
        result = Result(
            "fallback",
            "low_confidence",
            "Mensagem de teste."
        )

        registrar_fallback(result, dia=self.today)

        demanda = DemandaNaoAtendida.objects.get()

        self.assertEqual(demanda.quantidade, 1)
        self.assertEqual(demanda.motivo, "low_confidence")

    def test_agrupar_ocorrencias(self):
        result = Result(
            "fallback",
            "low_confidence",
            "Mensagem de teste."
        )

        for _ in range(3):
            registrar_fallback(result, dia=self.today)

        self.assertEqual(
            DemandaNaoAtendida.objects.count(), 1
        )

        self.assertEqual(
            DemandaNaoAtendida.objects.get().quantidade, 3
        )

    def test_nao_registrar_resposta(self):
        result = Result(
            "answer",
            "matched",
            "Resposta sintética."
        )

        registrar_fallback(result, dia=self.today)

        self.assertEqual(
            DemandaNaoAtendida.objects.count(), 0
        )

    def test_nao_registrar_validacao_ou_erro(self):
        for kind in ["validation", "error"]:
            result = Result(
                kind,
                "technical_test",
                "Mensagem de teste."
            )

            registrar_fallback(result, dia=self.today)

        self.assertEqual(
            DemandaNaoAtendida.objects.count(), 0
        )

    def test_api_registra_fallback(self):
        response = self.client.post(
            "/api/v1/messages/",
            data=json.dumps({
                "question": "Pergunta desconhecida"
            }),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["kind"], "fallback")

        self.assertEqual(
            DemandaNaoAtendida.objects.count(), 1
        )

    def test_api_nao_registra_dados_pessoais(self):
        response = self.client.post(
            "/api/v1/messages/",
            data=json.dumps({
                "question": "Meu email é teste@example.com"
            }),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 400)

        self.assertEqual(
            DemandaNaoAtendida.objects.count(), 0
        )
