import json

from django.test import TestCase


class ChatbotAPITests(TestCase):

    def test_post_valid_question(self):
        response = self.client.post(
            "/api/v1/messages/",
            data=json.dumps({
                "question": "O que é a AGINOV?"
            }),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 200)

        result = response.json()

        self.assertIn("kind", result)
        self.assertIn("message", result)

    def test_invalid_json(self):
        response = self.client.post(
            "/api/v1/messages/",
            data="{",
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            response.json()["kind"],
            "validation"
        )

    def test_get_not_allowed(self):
        response = self.client.get(
            "/api/v1/messages/"
        )

        self.assertEqual(response.status_code, 405)

    def test_empty_question(self):
        response = self.client.post(
            "/api/v1/messages/",
            data=json.dumps({
                "question": ""
            }),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 400)
