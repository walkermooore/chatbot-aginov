import json

from django.test import TestCase
from django.test import Client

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

class ChatbotSecurityTests(TestCase):

    def setUp(self):
        self.client = Client(enforce_csrf_checks=True)

        self.payload = json.dumps({
            "question": "O que é a AGINOV?"
        })

    def test_csrf_cookie_available(self):
        response = self.client.get("/api/v1/csrf/")

        self.assertEqual(response.status_code, 200)
        self.assertIn("csrftoken", response.cookies)

    def test_post_without_csrf_token(self):
        response = self.client.post(
            "/api/v1/messages/",
            data=self.payload,
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 403)

    def test_post_with_invalid_csrf_token(self):
        self.client.get("/api/v1/csrf/")

        response = self.client.post(
            "/api/v1/messages/",
            data=self.payload,
            content_type="application/json",
            HTTP_X_CSRFTOKEN="invalid-token"
        )

        self.assertEqual(response.status_code, 403)

    def test_post_with_valid_csrf_token(self):
        self.client.get("/api/v1/csrf/")

        token = self.client.cookies["csrftoken"].value

        response = self.client.post(
            "/api/v1/messages/",
            data=self.payload,
            content_type="application/json",
            HTTP_X_CSRFTOKEN=token
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("kind", response.json())
        self.assertIn("message", response.json())