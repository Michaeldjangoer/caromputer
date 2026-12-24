"""Registration, session entry points, and public profiles."""

from django.contrib.auth import get_user_model, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone

from .forms import ProfileForm, RegisterForm
from .models import Profile

User = get_user_model()


class AccountLoginView(LoginView):
    template_name = "accounts/login.html"
    redirect_authenticated_user = True


class AccountLogoutView(LogoutView):
    """POST-only logout; the site navigation submits a CSRF-protected form."""

    next_page = "home"


def register(request):
    if request.user.is_authenticated:
        return redirect("accounts:profile_self")

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("accounts:profile_detail", username=user.username)
    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})


@login_required
def profile_self(request):
    return redirect("accounts:profile_detail", username=request.user.username)


def profile_detail(request, username):
    profile_user = get_object_or_404(User, username=username)
    profile, _ = Profile.objects.get_or_create(
        user=profile_user,
        defaults={"display_name": profile_user.get_username()},
    )
    published_posts = profile_user.posts.filter(
        published_at__lte=timezone.now()
    ).select_related("author__profile")
    context = {
        "profile_user": profile_user,
        "profile": profile,
        "posts": published_posts[:5],
        "post_count": published_posts.count(),
        "is_owner": request.user == profile_user,
    }
    return render(request, "accounts/profile.html", context)


@login_required
def profile_edit(request):
    profile, _ = Profile.objects.get_or_create(
        user=request.user,
        defaults={"display_name": request.user.get_username()},
    )

    if request.method == "POST":
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect(
                "accounts:profile_detail", username=request.user.username
            )
    else:
        form = ProfileForm(instance=profile)

    context = {
        "form": form,
        "profile": profile,
        "cancel_url": reverse(
            "accounts:profile_detail", kwargs={"username": request.user.username}
        ),
    }
    return render(request, "accounts/profile_edit.html", context)
