
from django.test import TestCase

from chatbot.models import Categoria


class InterfaceTests(TestCase):

    @classmethod
    def setUpTestData(cls):
        Categoria.objects.create(
            codigo="institucional",
            rotulo="Institucional"
        )

    def test_pagina_inicial(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)

        self.assertTemplateUsed(
            response,
            "chatbot/index.html"
        )

        self.assertContains(
            response,
            "Assistente Virtual"
        )

    def test_listagem_de_categorias(self):
        response = self.client.get("/api/v1/categories/")

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.json()["categories"],
            [
                {
                    "codigo": "institucional",
                    "rotulo": "Institucional"
                }
            ]
        )