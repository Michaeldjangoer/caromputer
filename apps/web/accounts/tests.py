from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Profile

User = get_user_model()
PASSWORD = "Caromputer!2026"


class RegistrationTests(TestCase):
    def test_register_creates_user_profile_and_logs_in(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "username": "driver",
                "email": "Driver@Example.com",
                "password1": PASSWORD,
                "password2": PASSWORD,
            },
        )

        user = User.objects.get(username="driver")
        self.assertEqual(user.email, "driver@example.com")
        self.assertTrue(
            Profile.objects.filter(user=user, display_name="driver").exists()
        )
        self.assertRedirects(
            response,
            reverse("accounts:profile_detail", kwargs={"username": "driver"}),
        )
        self.assertEqual(int(self.client.session["_auth_user_id"]), user.pk)

    def test_register_rejects_duplicate_email_case_insensitively(self):
        User.objects.create_user(
            username="existing",
            email="driver@example.com",
            password=PASSWORD,
        )

        response = self.client.post(
            reverse("accounts:register"),
            {
                "username": "driver",
                "email": "DRIVER@example.com",
                "password1": PASSWORD,
                "password2": PASSWORD,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "An account with that email address already exists.")
        self.assertFalse(User.objects.filter(username="driver").exists())

    def test_register_rejects_duplicate_username_case_insensitively(self):
        User.objects.create_user(
            username="Driver",
            email="first@example.com",
            password=PASSWORD,
        )

        response = self.client.post(
            reverse("accounts:register"),
            {
                "username": "driver",
                "email": "second@example.com",
                "password1": PASSWORD,
                "password2": PASSWORD,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "A user with that username already exists.")
        self.assertEqual(User.objects.count(), 1)

    def test_register_rejects_mismatched_passwords(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "username": "driver",
                "email": "driver@example.com",
                "password1": PASSWORD,
                "password2": "SomethingElse!2026",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="driver").exists())

    def test_register_page_loads_only_local_assets(self):
        response = self.client.get(reverse("accounts:register"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Create your account.")
        self.assertNotContains(response, "<script")
        self.assertNotContains(response, "fonts.googleapis")
        self.assertNotContains(response, "cdn.")


class LoginLogoutTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="driver",
            email="driver@example.com",
            password=PASSWORD,
        )

    def test_login_with_username_and_password(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"username": "driver", "password": PASSWORD},
        )

        self.assertRedirects(
            response,
            reverse("accounts:profile_self"),
            fetch_redirect_response=False,
        )
        self.assertEqual(int(self.client.session["_auth_user_id"]), self.user.pk)

    def test_login_rejects_wrong_password(self):
        response = self.client.post(
            reverse("accounts:login"),
            {"username": "driver", "password": "wrong-password"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_logout_is_post_only_and_clears_session(self):
        self.client.force_login(self.user)

        get_response = self.client.get(reverse("accounts:logout"))
        self.assertEqual(get_response.status_code, 405)
        self.assertIn("_auth_user_id", self.client.session)

        post_response = self.client.post(reverse("accounts:logout"))
        self.assertRedirects(
            post_response,
            reverse("home"),
            fetch_redirect_response=False,
        )
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_navigation_switches_between_guest_and_member_links(self):
        guest_response = self.client.get(reverse("home"))
        self.assertContains(guest_response, f'href="{reverse("accounts:login")}"')
        self.assertContains(guest_response, f'href="{reverse("accounts:register")}"')
        self.assertNotContains(guest_response, ">Log out<")

        self.client.force_login(self.user)
        member_response = self.client.get(reverse("home"))
        self.assertContains(member_response, f'href="{reverse("accounts:profile_self")}"')
        self.assertContains(member_response, ">Log out<")
        self.assertNotContains(member_response, f'href="{reverse("accounts:register")}"')


class ProfileTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="driver",
            email="driver@example.com",
            password=PASSWORD,
        )
        self.other_user = User.objects.create_user(
            username="builder",
            email="builder@example.com",
            password=PASSWORD,
        )
        self.profile = self.user.profile
        self.profile.display_name = "Road Runner"
        self.profile.bio = "I build engines and keyboards."
        self.profile.website_url = "https://example.com/road"
        self.profile.social_url = "https://example.com/@road"
        self.profile.save()

    def test_public_profile_shows_fields_and_join_date(self):
        response = self.client.get(
            reverse("accounts:profile_detail", kwargs={"username": "driver"})
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Road Runner")
        self.assertContains(response, "@driver")
        self.assertContains(response, "I build engines and keyboards.")
        self.assertContains(response, "https://example.com/road")
        self.assertContains(response, "https://example.com/@road")
        self.assertContains(response, "Joined")
        self.assertNotContains(response, "driver@example.com")

    def test_profile_self_requires_login_and_redirects_to_public_profile(self):
        profile_url = reverse("accounts:profile_self")

        anonymous = self.client.get(profile_url)
        self.assertRedirects(
            anonymous,
            f"{reverse('accounts:login')}?next={profile_url}",
            fetch_redirect_response=False,
        )

        self.client.force_login(self.user)
        response = self.client.get(profile_url)
        self.assertRedirects(
            response,
            reverse("accounts:profile_detail", kwargs={"username": "driver"}),
            fetch_redirect_response=False,
        )

    def test_owner_can_edit_own_profile(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("accounts:profile_edit"),
            {
                "display_name": "Road Runner Updated",
                "bio": "New bio.",
                "website_url": "https://example.org/me",
                "social_url": "",
            },
        )

        self.assertRedirects(
            response,
            reverse("accounts:profile_detail", kwargs={"username": "driver"}),
        )
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.display_name, "Road Runner Updated")
        self.assertEqual(self.profile.bio, "New bio.")
        self.assertEqual(self.profile.website_url, "https://example.org/me")
        self.assertEqual(self.profile.social_url, "")

    def test_profile_edit_requires_login(self):
        response = self.client.get(reverse("accounts:profile_edit"))

        self.assertRedirects(
            response,
            f"{reverse('accounts:login')}?next={reverse('accounts:profile_edit')}",
            fetch_redirect_response=False,
        )

    def test_profile_edit_rejects_invalid_links(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("accounts:profile_edit"),
            {
                "display_name": "Road Runner",
                "bio": "",
                "website_url": "not-a-url",
                "social_url": "",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter a valid URL.")
        self.profile.refresh_from_db()
        self.assertEqual(self.profile.website_url, "https://example.com/road")

    def test_editing_profile_only_changes_the_logged_in_user(self):
        self.client.force_login(self.other_user)
        response = self.client.post(
            reverse("accounts:profile_edit"),
            {
                "display_name": "Builder",
                "bio": "Other bio.",
                "website_url": "",
                "social_url": "",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.profile.refresh_from_db()
        self.other_user.profile.refresh_from_db()
        self.assertEqual(self.profile.display_name, "Road Runner")
        self.assertEqual(self.other_user.profile.display_name, "Builder")

    def test_profile_page_loads_only_local_assets(self):
        response = self.client.get(
            reverse("accounts:profile_detail", kwargs={"username": "driver"})
        )

        self.assertNotContains(response, "<script")
        self.assertNotContains(response, "fonts.googleapis")
        self.assertNotContains(response, "cdn.")
