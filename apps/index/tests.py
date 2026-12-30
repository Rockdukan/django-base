from django.test import TestCase


class SmokeTests(TestCase):
    def test_index(self):
        self.assertEqual(self.client.get("/").status_code, 200)

    def test_healthz(self):
        self.assertEqual(self.client.get("/healthz").status_code, 200)

    def test_admin_requires_login(self):
        self.assertEqual(self.client.get("/cabinet/").status_code, 302)
