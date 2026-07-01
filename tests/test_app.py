import unittest

from app import create_app
from model import Contact, db, seed_data


class PortfolioAppTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app({
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            "SQLALCHEMY_ENGINE_OPTIONS": {},
        })
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.drop_all()
        db.create_all()
        seed_data(self.app)
        self.client = self.app.test_client()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_homepage_uses_flask_static_urls(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"/static/css/style.css", response.data)
        self.assertIn(b"/static/js/script.js", response.data)

    def test_static_assets_are_served(self):
        css_response = self.client.get("/static/css/style.css")
        self.assertEqual(css_response.status_code, 200)
        js_response = self.client.get("/static/js/script.js")
        self.assertEqual(js_response.status_code, 200)

    def test_contact_form_posts_to_database(self):
        response = self.client.post("/contact", data={
            "name": "Budi",
            "email": "budi@example.com",
            "subject": "Kolaborasi",
            "message": "Halo, saya ingin bekerja sama."
        })

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Pesan berhasil dikirim", response.data)
        contact = Contact.query.filter_by(email="budi@example.com").first()
        self.assertIsNotNone(contact)
        self.assertEqual(contact.name, "Budi")
        self.assertEqual(contact.subject, "Kolaborasi")


if __name__ == "__main__":
    unittest.main()
