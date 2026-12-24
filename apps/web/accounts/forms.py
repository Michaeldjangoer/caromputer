"""Forms for registration and profile editing."""

from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from .models import Profile

User = get_user_model()


class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        help_text="Used only for account contact. It is not shown publicly.",
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")

    def clean_username(self):
        username = super().clean_username()
        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError(
                "A user with that username already exists."
            )
        return username

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with that email address already exists."
            )
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user


class ProfileForm(forms.ModelForm):
    display_name = forms.CharField(
        max_length=80,
        required=True,
        label="Display name",
        widget=forms.TextInput(attrs={"autocomplete": "name"}),
        help_text="The name shown on your public profile and blog posts.",
    )

    class Meta:
        model = Profile
        fields = ("display_name", "bio", "website_url", "social_url")
        labels = {
            "bio": "Short bio",
            "website_url": "Website",
            "social_url": "Social link",
        }
        widgets = {
            "bio": forms.Textarea(
                attrs={
                    "rows": 5,
                    "placeholder": "What do you build, drive, or write about?",
                }
            ),
            "website_url": forms.URLInput(
                attrs={"placeholder": "https://example.com"}
            ),
            "social_url": forms.URLInput(
                attrs={"placeholder": "https://example.com/your-handle"}
            ),
        }
        help_texts = {
            "bio": "Up to 500 characters.",
            "website_url": "Optional. Include https://.",
            "social_url": "Optional. One social profile link, including https://.",
        }
