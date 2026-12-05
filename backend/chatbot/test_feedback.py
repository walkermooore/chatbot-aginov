
from unittest.mock import patch

from django.test import Client, TestCase
from django.utils import timezone

from chatbot.models import AvaliacaoResposta


class FeedbackTests(TestCase):

    def obter_token(self):
        response = self.client.post(
            "/api/v1/messages/",
            {"question": "O que é a AGINOV?"},
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["kind"], "fallback")
        self.assertIn("feedback_token", response.json())

        return response.json()["feedback_token"]

    def enviar_avaliacao(self, token, util):
        return self.client.post(
            "/api/v1/feedback/",
            {
                "token": token,
                "util": util,
            },
            content_type="application/json",
        )

    def test_avaliacao_positiva(self):
        token = self.obter_token()

        response = self.enviar_avaliacao(token, True)

        self.assertEqual(response.status_code, 201)

        avaliacao = AvaliacaoResposta.objects.get()

        self.assertTrue(avaliacao.util)
        self.assertEqual(avaliacao.dia, timezone.localdate())

    def test_avaliacao_negativa(self):
        token = self.obter_token()

        response = self.enviar_avaliacao(token, False)

        self.assertEqual(response.status_code, 201)
        self.assertFalse(AvaliacaoResposta.objects.get().util)

    def test_avaliacao_duplicada(self):
        token = self.obter_token()

        primeira = self.enviar_avaliacao(token, True)
        segunda = self.enviar_avaliacao(token, False)

        self.assertEqual(primeira.status_code, 201)
        self.assertEqual(segunda.status_code, 409)
        self.assertEqual(AvaliacaoResposta.objects.count(), 1)
        self.assertTrue(AvaliacaoResposta.objects.get().util)

    def test_token_invalido(self):
        response = self.enviar_avaliacao(
            "token-invalido",
            True,
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(AvaliacaoResposta.objects.count(), 0)

    def test_token_expirado(self):
        token = self.obter_token()

        with patch(
            "chatbot.feedback_service.TOKEN_MAX_AGE",
            -1,
        ):
            response = self.enviar_avaliacao(token, True)

        self.assertEqual(response.status_code, 400)
        self.assertEqual(AvaliacaoResposta.objects.count(), 0)

    def test_tipo_avaliacao_invalido(self):
        token = self.obter_token()

        response = self.enviar_avaliacao(token, "sim")

        self.assertEqual(response.status_code, 400)
        self.assertEqual(AvaliacaoResposta.objects.count(), 0)

    def test_preservacao_tipo_fallback(self):
        token = self.obter_token()

        response = self.enviar_avaliacao(token, True)

        self.assertEqual(response.status_code, 201)

        self.assertEqual(
            AvaliacaoResposta.objects.get().tipo,
            "fallback",
        )

    def test_validacao_nao_gera_token(self):
        response = self.client.post(
            "/api/v1/messages/",
            {"question": ""},
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertNotIn("feedback_token", response.json())

    def test_get_nao_permitido(self):
        response = self.client.get("/api/v1/feedback/")

        self.assertEqual(response.status_code, 405)

    def test_protecao_csrf(self):
        token = self.obter_token()

        client = Client(enforce_csrf_checks=True)

        client.get("/api/v1/csrf/")

        payload = {
            "token": token,
            "util": True,
        }

        response = client.post(
            "/api/v1/feedback/",
            payload,
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 403)
        self.assertEqual(AvaliacaoResposta.objects.count(), 0)

        response = client.post(
            "/api/v1/feedback/",
            payload,
            content_type="application/json",
            HTTP_X_CSRFTOKEN=client.cookies["csrftoken"].value,
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(AvaliacaoResposta.objects.count(), 1)
