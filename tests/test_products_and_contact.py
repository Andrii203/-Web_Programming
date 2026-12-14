import io
import os
import tempfile
import unittest
from app import app


class ProductAndContactTestCase(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        app.config["TESTING"] = True
        app.config["WTF_CSRF_ENABLED"] = False
        app.config["TINYDB_PATH"] = os.path.join(self.temp_dir.name, "test_products.json")
        app.config["UPLOAD_FOLDER"] = os.path.join(self.temp_dir.name, "uploads")
        app.config["LOG_FILE"] = os.path.join(self.temp_dir.name, "test_contact.log")
        os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
        self.client = app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_products_crud(self):
        list_resp = self.client.get("/product")
        self.assertEqual(list_resp.status_code, 200)
        self.assertIn(b"Laptop", list_resp.data)

        fake_png = (io.BytesIO(b"\x89PNG\r\n\x1a\nfakeimage"), "item.png")
        add_resp = self.client.post(
            "/product/add",
            data={
                "name": "Monitor 4K",
                "content": "Професійний IPS монітор 27 дюймів із точним кольоропередаванням.",
                "price": "550.50",
                "category": "accessories",
                "quantity": "7",
                "image": fake_png
            },
            content_type="multipart/form-data",
            follow_redirects=True
        )
        self.assertEqual(add_resp.status_code, 200)
        self.assertIn(b"Monitor 4K", add_resp.data)

        detail_resp = self.client.get("/product/4")
        self.assertEqual(detail_resp.status_code, 200)
        self.assertIn(b"550.50", detail_resp.data)

        edit_resp = self.client.post(
            "/product/4/edit",
            data={
                "name": "Monitor 4K Pro",
                "content": "Оновлений опис монітора 27 дюймів з підтримкою HDR.",
                "price": "599.99",
                "category": "accessories",
                "quantity": "10"
            },
            content_type="multipart/form-data",
            follow_redirects=True
        )
        self.assertEqual(edit_resp.status_code, 200)
        self.assertIn(b"Monitor 4K Pro", edit_resp.data)
        self.assertIn(b"599.99", edit_resp.data)

        del_resp = self.client.post("/product/4/delete", follow_redirects=True)
        self.assertEqual(del_resp.status_code, 200)
        self.assertNotIn(b"Monitor 4K Pro", del_resp.data)

        not_found = self.client.get("/product/4")
        self.assertEqual(not_found.status_code, 404)

    def test_contact_wtf_form(self):
        invalid_resp = self.client.post(
            "/contact",
            data={
                "name": "Ab",
                "email": "wrong-email",
                "phone": "12345",
                "subject": "general",
                "message": "Test"
            },
            follow_redirects=True
        )
        self.assertEqual(invalid_resp.status_code, 200)
        self.assertIn("Помилка валідації форми".encode("utf-8"), invalid_resp.data)

        valid_resp = self.client.post(
            "/contact",
            data={
                "name": "Andrii",
                "email": "andrii@example.com",
                "phone": "+380991234567",
                "subject": "development",
                "message": "Добрий день! Потрібна консультація щодо проєкту."
            },
            follow_redirects=True
        )
        self.assertEqual(valid_resp.status_code, 200)
        self.assertIn("успішно відправлено".encode("utf-8"), valid_resp.data)
        self.assertTrue(os.path.exists(app.config["LOG_FILE"]))


if __name__ == "__main__":
    unittest.main()
