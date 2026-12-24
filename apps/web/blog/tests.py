from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Post

User = get_user_model()
PASSWORD = "Caromputer!2026"


class BlogTestBase(TestCase):
    def setUp(self):
        self.alice = User.objects.create_user(
            username="alice",
            email="alice@example.com",
            password=PASSWORD,
        )
        self.bob = User.objects.create_user(
            username="bob",
            email="bob@example.com",
            password=PASSWORD,
        )
        self.alice.profile.display_name = "Alice Builder"
        self.alice.profile.save()
        self.bob.profile.display_name = "Bob Driver"
        self.bob.profile.save()

    def make_post(self, author=None, title="First post", slug="first-post", **kwargs):
        defaults = {
            "author": author or self.alice,
            "title": title,
            "slug": slug,
            "body": "Hello **world**.",
            "published_at": timezone.now() - timedelta(hours=1),
        }
        defaults.update(kwargs)
        return Post.objects.create(**defaults)


class PublicBlogTests(BlogTestBase):
    def test_post_list_is_public_and_ordered_latest_first(self):
        older = self.make_post(
            title="Older post",
            slug="older-post",
            published_at=timezone.now() - timedelta(days=2),
        )
        newer = self.make_post(
            title="Newer post",
            slug="newer-post",
            published_at=timezone.now() - timedelta(hours=2),
        )

        response = self.client.get(reverse("blog:list"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "blog/post_list.html")
        self.assertContains(response, "Older post")
        self.assertContains(response, "Newer post")
        self.assertContains(response, "Alice Builder")
        self.assertLess(
            response.content.index(newer.title.encode()),
            response.content.index(older.title.encode()),
        )

    def test_empty_blog_list_has_a_useful_empty_state(self):
        response = self.client.get(reverse("blog:list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "The first post is waiting to be written.")

    def test_post_detail_renders_markdown_and_sanitizes_html(self):
        post = self.make_post(
            title="Safe post",
            slug="safe-post",
            body=(
                "## Heading\n\n"
                "Hello **world** and [safe](https://example.com).\n\n"
                "[bad](javascript:alert(1))\n\n"
                "<script>alert('xss')</script>\n\n"
                "<img src=x onerror=alert(1)>\n\n"
                "```python\nprint('hi')\n```"
            ),
        )

        response = self.client.get(post.get_absolute_url())

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "blog/post_detail.html")
        self.assertContains(response, "<h2>Heading</h2>", html=True)
        self.assertContains(response, "<strong>world</strong>", html=True)
        self.assertContains(response, 'href="https://example.com"')
        self.assertContains(response, 'rel="noopener noreferrer"')
        self.assertContains(response, "language-python")
        self.assertNotContains(response, "<script")
        self.assertNotContains(response, "javascript:")
        self.assertNotContains(response, "onerror")
        self.assertNotContains(response, "<img")

    def test_future_post_is_hidden_from_public_lists_and_detail(self):
        future = self.make_post(
            title="Scheduled post",
            slug="scheduled-post",
            published_at=timezone.now() + timedelta(days=1),
        )

        list_response = self.client.get(reverse("blog:list"))
        author_response = self.client.get(
            reverse("blog:author_posts", kwargs={"username": "alice"})
        )
        profile_response = self.client.get(
            reverse("accounts:profile_detail", kwargs={"username": "alice"})
        )
        detail_response = self.client.get(future.get_absolute_url())

        self.assertNotContains(list_response, "Scheduled post")
        self.assertNotContains(author_response, "Scheduled post")
        self.assertNotContains(profile_response, "Scheduled post")
        self.assertEqual(detail_response.status_code, 404)

    def test_author_can_preview_future_post_and_sees_it_in_archive(self):
        future = self.make_post(
            title="Scheduled post",
            slug="scheduled-post",
            published_at=timezone.now() + timedelta(days=1),
        )
        self.client.force_login(self.alice)

        detail_response = self.client.get(future.get_absolute_url())
        archive_response = self.client.get(
            reverse("blog:author_posts", kwargs={"username": "alice"})
        )

        self.assertEqual(detail_response.status_code, 200)
        self.assertContains(detail_response, "Scheduled post.")
        self.assertContains(archive_response, "Scheduled post")
        self.assertContains(archive_response, "Scheduled")

    def test_author_posts_page_lists_only_that_authors_posts(self):
        self.make_post(author=self.alice, title="Alice post", slug="alice-post")
        self.make_post(author=self.bob, title="Bob post", slug="bob-post")

        response = self.client.get(
            reverse("blog:author_posts", kwargs={"username": "alice"})
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Posts by Alice Builder.")
        self.assertContains(response, "Alice post")
        self.assertNotContains(response, "Bob post")

    def test_public_profile_shows_latest_published_posts(self):
        self.make_post(title="Profile post", slug="profile-post")

        response = self.client.get(
            reverse("accounts:profile_detail", kwargs={"username": "alice"})
        )

        self.assertContains(response, "Profile post")
        self.assertContains(response, "All posts by Alice Builder")

    def test_blog_pages_load_only_local_assets(self):
        post = self.make_post()

        for url in (
            reverse("blog:list"),
            post.get_absolute_url(),
            reverse("blog:author_posts", kwargs={"username": "alice"}),
        ):
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertNotContains(response, "<script")
                self.assertNotContains(response, "fonts.googleapis")
                self.assertNotContains(response, "cdn.")


class BlogWriteTests(BlogTestBase):
    def test_create_requires_login(self):
        create_url = reverse("blog:create")

        get_response = self.client.get(create_url)
        post_response = self.client.post(
            create_url,
            {"title": "No auth", "body": "Body", "slug": "", "published_at": ""},
        )

        self.assertRedirects(
            get_response,
            f"{reverse('accounts:login')}?next={create_url}",
            fetch_redirect_response=False,
        )
        self.assertRedirects(
            post_response,
            f"{reverse('accounts:login')}?next={create_url}",
            fetch_redirect_response=False,
        )
        self.assertEqual(Post.objects.count(), 0)

    def test_logged_in_user_can_create_post_with_generated_slug(self):
        self.client.force_login(self.alice)

        response = self.client.post(
            reverse("blog:create"),
            {
                "title": "My First Build",
                "slug": "",
                "body": "## Specs\n\nA **great** build.",
                "published_at": "",
            },
        )

        post = Post.objects.get()
        self.assertEqual(post.author, self.alice)
        self.assertEqual(post.slug, "my-first-build")
        self.assertIsNotNone(post.published_at)
        self.assertRedirects(response, post.get_absolute_url())
        detail = self.client.get(post.get_absolute_url())
        self.assertContains(detail, "My First Build")
        self.assertContains(detail, "<h2>Specs</h2>", html=True)

    def test_generated_slugs_get_a_unique_suffix(self):
        self.client.force_login(self.alice)
        payload = {
            "title": "Same Title",
            "slug": "",
            "body": "Body",
            "published_at": "",
        }

        self.client.post(reverse("blog:create"), payload)
        self.client.post(reverse("blog:create"), payload)

        self.assertEqual(
            list(Post.objects.order_by("pk").values_list("slug", flat=True)),
            ["same-title", "same-title-2"],
        )

    def test_custom_slug_is_normalized_and_duplicate_is_rejected(self):
        self.client.force_login(self.alice)
        first = self.client.post(
            reverse("blog:create"),
            {
                "title": "Custom slug post",
                "slug": "Custom Slug!",
                "body": "Body",
                "published_at": "",
            },
        )
        self.assertEqual(first.status_code, 302)
        self.assertTrue(Post.objects.filter(slug="custom-slug").exists())

        duplicate = self.client.post(
            reverse("blog:create"),
            {
                "title": "Another post",
                "slug": "custom-slug",
                "body": "Body",
                "published_at": "",
            },
        )
        self.assertEqual(duplicate.status_code, 200)
        self.assertContains(duplicate, "That slug is already in use.")
        self.assertEqual(Post.objects.count(), 1)

    def test_author_can_edit_own_post(self):
        post = self.make_post()
        self.client.force_login(self.alice)

        response = self.client.post(
            reverse("blog:edit", kwargs={"slug": post.slug}),
            {
                "title": "Updated title",
                "slug": post.slug,
                "body": "Updated **body**.",
                "published_at": timezone.localtime(post.published_at).strftime(
                    "%Y-%m-%dT%H:%M"
                ),
            },
        )

        self.assertRedirects(response, post.get_absolute_url())
        post.refresh_from_db()
        self.assertEqual(post.title, "Updated title")
        self.assertEqual(post.body, "Updated **body**.")

    def test_other_user_cannot_edit_or_delete_a_post(self):
        post = self.make_post()
        self.client.force_login(self.bob)

        edit_url = reverse("blog:edit", kwargs={"slug": post.slug})
        delete_url = reverse("blog:delete", kwargs={"slug": post.slug})

        self.assertEqual(self.client.get(edit_url).status_code, 404)
        self.assertEqual(
            self.client.post(
                edit_url,
                {"title": "Hijacked", "slug": post.slug, "body": "Nope"},
            ).status_code,
            404,
        )
        self.assertEqual(self.client.get(delete_url).status_code, 404)
        self.assertEqual(self.client.post(delete_url).status_code, 404)
        post.refresh_from_db()
        self.assertEqual(post.title, "First post")

    def test_author_can_delete_own_post(self):
        post = self.make_post()
        self.client.force_login(self.alice)
        delete_url = reverse("blog:delete", kwargs={"slug": post.slug})

        confirm = self.client.get(delete_url)
        self.assertEqual(confirm.status_code, 200)
        self.assertContains(confirm, "Delete this post?")

        response = self.client.post(delete_url)
        self.assertRedirects(
            response,
            reverse("blog:author_posts", kwargs={"username": "alice"}),
        )
        self.assertFalse(Post.objects.filter(pk=post.pk).exists())

    def test_edit_and_delete_require_login(self):
        post = self.make_post()
        edit_url = reverse("blog:edit", kwargs={"slug": post.slug})
        delete_url = reverse("blog:delete", kwargs={"slug": post.slug})

        self.assertEqual(self.client.get(edit_url).status_code, 302)
        self.assertEqual(self.client.post(delete_url).status_code, 302)
        self.assertTrue(Post.objects.filter(pk=post.pk).exists())

    def test_post_form_page_loads_only_local_assets(self):
        self.client.force_login(self.alice)
        response = self.client.get(reverse("blog:create"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Write a post.")
        self.assertNotContains(response, "<script")
        self.assertNotContains(response, "fonts.googleapis")
        self.assertNotContains(response, "cdn.")
