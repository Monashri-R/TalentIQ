
import unittest

from app import create_app


class TestRoutes(unittest.TestCase):

    def setUp(self):
        self.app = create_app()
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_dashboard_page(self):
        response = self.client.get("/dashboard")
        self.assertEqual(response.status_code, 200)

    def test_results_page(self):
        response = self.client.get("/results")
        self.assertEqual(response.status_code, 200)

    def test_reports_page(self):
        response = self.client.get("/reports")
        self.assertEqual(response.status_code, 200)

    def test_settings_page(self):
        response = self.client.get("/settings")
        self.assertEqual(response.status_code, 200)


if __name__ == "__main__":
    unittest.main()
