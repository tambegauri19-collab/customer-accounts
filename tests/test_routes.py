
import unittest
import json

from service import create_app, db


class TestAccountRoutes(unittest.TestCase):

    def setUp(self):
        self.app = create_app({
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
        })
        self.client = self.app.test_client()

        with self.app.app_context():
            db.drop_all()
            db.create_all()

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()

    def create_test_account(self):
        return self.client.post(
            "/accounts",
            data=json.dumps({
                "name": "Test User",
                "email": "test@example.com"
            }),
            content_type="application/json"
        )

    def test_create_account(self):
        response = self.create_test_account()
        self.assertEqual(response.status_code, 201)

    def test_list_accounts(self):
        self.create_test_account()
        response = self.client.get("/accounts")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.get_json()), 1)

    def test_read_account(self):
        self.create_test_account()
        response = self.client.get("/accounts/1")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["name"], "Test User")

    def test_update_account(self):
        self.create_test_account()
        response = self.client.put(
            "/accounts/1",
            data=json.dumps({"name": "Updated User"}),
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["name"], "Updated User")

    def test_delete_account(self):
        self.create_test_account()
        response = self.client.delete("/accounts/1")
        self.assertEqual(response.status_code, 204)

    def test_read_account_not_found(self):
        response = self.client.get("/accounts/999")
        self.assertEqual(response.status_code, 404)

    def test_delete_account_not_found(self):
        response = self.client.delete("/accounts/999")
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
