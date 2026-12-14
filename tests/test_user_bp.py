import unittest
from app import app


class UserBlueprintTestCase(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        app.config["WTF_CSRF_ENABLED"] = False
        self.client = app.test_client()

    def test_hello_route(self):
        response = self.client.get("/hello")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Hello, world!", response.data)

    def test_greetings_page(self):
        response = self.client.get("/users/hi/John?age=30")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"JOHN", response.data)
        self.assertIn(b"30", response.data)

    def test_admin_redirect_page(self):
        response = self.client.get("/users/admin", follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"ADMINISTRATOR", response.data)
        self.assertIn(b"45", response.data)

    def test_login_and_profile_session(self):
        unauth = self.client.get("/users/profile", follow_redirects=True)
        self.assertEqual(unauth.status_code, 200)
        self.assertIn(b"Login", unauth.data)

        login_resp = self.client.post(
            "/users/login",
            data={"username": "user1", "password": "password123"},
            follow_redirects=True
        )
        self.assertEqual(login_resp.status_code, 200)
        self.assertIn("Ласкаво просимо".encode("utf-8"), login_resp.data)
        self.assertIn(b"user1", login_resp.data)

    def test_cookies_and_theme(self):
        with self.client.session_transaction() as sess:
            sess["username"] = "user1"

        add_resp = self.client.post(
            "/users/cookies/add",
            data={"cookie_key": "demo_key", "cookie_value": "demo_val", "cookie_max_age": "60"},
            follow_redirects=True
        )
        self.assertEqual(add_resp.status_code, 200)
        self.assertIn(b"demo_key", add_resp.data)

        theme_resp = self.client.get("/users/theme/dark", follow_redirects=True)
        self.assertEqual(theme_resp.status_code, 200)
        self.assertIn(b"bg-dark", theme_resp.data)


if __name__ == "__main__":
    unittest.main()
