import unittest

from app import app


class IndexTest(unittest.TestCase):
    def test_index_returns_greeting(self):
        with app.test_client() as client:
            response = client.get("/", query_string={"input": "Hola"})

        self.assertEqual(response.status_code, 200)
        self.assertIn("Hola", response.get_data(as_text=True))

    def test_index_escapes_user_input(self):
        with app.test_client() as client:
            response = client.get("/", query_string={"input": "<b>Hola</b>"})

        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "<h1>&lt;b&gt;Hola&lt;/b&gt;</h1>",
            response.get_data(as_text=True),
        )


if __name__ == "__main__":
    unittest.main()
