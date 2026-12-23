from django.test import SimpleTestCase
from django.urls import reverse

from .brands import BRANDS


class HomePageTests(SimpleTestCase):
    def test_landing_page_describes_techlovers_and_all_sub_brands(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "pages/home.html")
        self.assertContains(response, "TechLovers")
        self.assertContains(response, "Cars.")
        self.assertContains(response, "Computers.")
        for brand in BRANDS:
            self.assertContains(response, brand["name"])
            self.assertContains(response, f'href="{reverse(brand["url_name"])}"')

    def test_landing_page_loads_only_local_assets(self):
        response = self.client.get(reverse("home"))

        self.assertContains(response, "tokens.css")
        self.assertContains(response, "web/css/site.css")
        self.assertNotContains(response, "<script")
        self.assertNotContains(response, "fonts.googleapis")
        self.assertNotContains(response, "cdn.")
        self.assertNotContains(response, "unpkg.com")
        self.assertNotContains(response, "jsdelivr")


class BrandPlaceholderTests(SimpleTestCase):
    def test_every_brand_has_a_real_placeholder_page(self):
        for brand in BRANDS:
            with self.subTest(brand=brand["slug"]):
                response = self.client.get(reverse(brand["url_name"]))

                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, "pages/brand.html")
                self.assertContains(response, brand["name"])
                self.assertContains(response, brand["tagline"])
                self.assertContains(response, "This room is reserved.")
                self.assertContains(response, "Placeholder")
                for item in brand["focus"]:
                    self.assertContains(response, item)

    def test_brand_page_links_to_the_other_three_brands(self):
        response = self.client.get(reverse("brand-manufacturers"))

        for brand in BRANDS:
            if brand["slug"] != "manufacturers":
                self.assertContains(response, f'href="{reverse(brand["url_name"])}"')

    def test_carender_page_points_to_the_existing_repository(self):
        response = self.client.get(reverse("brand-carender"))

        self.assertContains(response, "https://github.com/Michaeldjangoer/cdsm")
        self.assertContains(response, "reserves its place here for now")

    def test_unknown_path_returns_404(self):
        response = self.client.get("/not-a-real-brand/")

        self.assertEqual(response.status_code, 404)

    def test_brand_pages_do_not_load_javascript(self):
        for brand in BRANDS:
            with self.subTest(brand=brand["slug"]):
                response = self.client.get(reverse(brand["url_name"]))
                self.assertNotContains(response, "<script")


class HealthCheckTests(SimpleTestCase):
    def test_health_check_returns_ok_json(self):
        response = self.client.get(reverse("health"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_health_check_is_read_only(self):
        response = self.client.post(reverse("health"))

        self.assertEqual(response.status_code, 405)
