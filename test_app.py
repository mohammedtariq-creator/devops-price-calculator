import unittest
from app import app


class TestPriceCalculator(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_home(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "healthy")

    def test_price_10km(self):
        response = self.client.get("/calculate?distance=10")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["total_price"], 150)

    def test_price_20km(self):
        response = self.client.get("/calculate?distance=20")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["total_price"], 250)

    def test_invalid_distance(self):
        response = self.client.get("/calculate?distance=-10")
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()