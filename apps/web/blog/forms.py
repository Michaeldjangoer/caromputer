"""Forms for writing and editing blog posts."""

from django import forms
from django.utils import timezone
from django.utils.text import slugify

from .models import Post


class PostForm(forms.ModelForm):
    slug = forms.CharField(
        required=False,
        max_length=200,
        label="Slug",
        help_text=(
            "Optional. Leave blank to generate from the title. Letters, "
            "numbers, and hyphens become the URL slug."
        ),
    )
    published_at = forms.DateTimeField(
        required=False,
        label="Publish date",
        widget=forms.DateTimeInput(
            attrs={"type": "datetime-local"},
            format="%Y-%m-%dT%H:%M",
        ),
        input_formats=[
            "%Y-%m-%dT%H:%M",
            "%Y-%m-%dT%H:%M:%S",
            "%Y-%m-%d %H:%M",
            "%Y-%m-%d %H:%M:%S",
        ],
        help_text=(
            "Leave blank to publish now. Times are UTC. A future time keeps "
            "the post hidden from public lists until then."
        ),
    )

    class Meta:
        model = Post
        fields = ("title", "slug", "body", "published_at")
        labels = {
            "title": "Title",
            "body": "Body (Markdown)",
        }
        widgets = {
            "title": forms.TextInput(
                attrs={"placeholder": "A clear, specific title"}
            ),
            "body": forms.Textarea(
                attrs={
                    "rows": 18,
                    "placeholder": (
                        "Write in Markdown. For example:\n\n"
                        "## A heading\n\n"
                        "A paragraph with **bold** text and a [link](https://example.com)."
                    ),
                }
            ),
        }
        help_texts = {
            "body": (
                "Markdown is supported: headings, lists, links, quotes, "
                "tables, and fenced code blocks. Raw HTML is sanitized before "
                "display."
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk and self.instance.published_at:
            self.initial["published_at"] = timezone.localtime(
                self.instance.published_at
            ).strftime("%Y-%m-%dT%H:%M")

    def clean_slug(self):
        raw_slug = self.cleaned_data.get("slug", "").strip()
        if not raw_slug:
            return ""
        slug = slugify(raw_slug)
        if not slug:
            raise forms.ValidationError(
                "Enter a slug using letters or numbers, or leave it blank."
            )
        existing = Post.objects.filter(slug=slug)
        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)
        if existing.exists():
            raise forms.ValidationError(
                "That slug is already in use. Choose another."
            )
        return slug

    def clean_published_at(self):
        value = self.cleaned_data.get("published_at")
        if value is None:
            if self.instance.pk and self.instance.published_at:
                return self.instance.published_at
            return timezone.now()
        return value
