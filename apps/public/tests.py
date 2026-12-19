from types import SimpleNamespace
from unittest.mock import patch

from django.test import SimpleTestCase


class PublicPageTests(SimpleTestCase):
    @patch("apps.public.views.Service.objects.filter", return_value=[])
    def test_homepage_renders_primary_actions_and_mortgage_disclaimer(self, _services):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Clear UK Mortgage Pathways")
        self.assertContains(response, "<table")
        self.assertContains(response, "Direct lender")
        self.assertContains(response, 'href="#free-guide"')
        self.assertContains(response, 'href="#consultation"')
        self.assertContains(
            response,
            "Your home may be repossessed if you do not keep up repayments on your mortgage.",
        )

    @patch(
        "apps.public.views.Service.objects.filter",
        return_value=[
            SimpleNamespace(title="First-time buyers", description="Buying your first home."),
        ],
    )
    def test_homepage_displays_active_database_services(self, _services):
        response = self.client.get("/")

        self.assertContains(response, "First-time buyers")
        self.assertContains(response, "Buying your first home.")

    def test_about_page_renders(self):
        response = self.client.get("/about/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "About Keesha Mortgage Vault")
