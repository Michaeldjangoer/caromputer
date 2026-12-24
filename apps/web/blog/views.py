"""Public blog reading and owner-only writing views."""

from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone

from accounts.models import Profile

from .forms import PostForm
from .models import Post

User = get_user_model()


def post_list(request):
    posts = Post.objects.filter(
        published_at__lte=timezone.now()
    ).select_related("author__profile")
    return render(request, "blog/post_list.html", {"posts": posts})


def post_detail(request, slug):
    post = get_object_or_404(
        Post.objects.select_related("author__profile"),
        slug=slug,
    )
    now = timezone.now()
    is_scheduled = post.published_at > now
    is_author = request.user.is_authenticated and post.author_id == request.user.id
    if is_scheduled and not is_author:
        raise Http404("Post not found")

    context = {
        "post": post,
        "is_scheduled": is_scheduled,
        "is_author": is_author,
    }
    return render(request, "blog/post_detail.html", context)


def author_posts(request, username):
    author = get_object_or_404(User, username=username)
    profile, _ = Profile.objects.get_or_create(
        user=author,
        defaults={"display_name": author.get_username()},
    )
    is_owner = request.user.is_authenticated and request.user == author
    posts = author.posts.select_related("author__profile")
    if not is_owner:
        posts = posts.filter(published_at__lte=timezone.now())

    context = {
        "author": author,
        "profile": profile,
        "posts": posts,
        "is_owner": is_owner,
    }
    return render(request, "blog/author_posts.html", context)


@login_required
def post_create(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect(post)
    else:
        form = PostForm()

    context = {
        "form": form,
        "is_edit": False,
        "cancel_url": reverse("blog:list"),
    }
    return render(request, "blog/post_form.html", context)


@login_required
def post_edit(request, slug):
    post = get_object_or_404(Post, slug=slug, author=request.user)

    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect(post)
    else:
        form = PostForm(instance=post)

    context = {
        "form": form,
        "post": post,
        "is_edit": True,
        "cancel_url": post.get_absolute_url(),
    }
    return render(request, "blog/post_form.html", context)


@login_required
def post_delete(request, slug):
    post = get_object_or_404(Post, slug=slug, author=request.user)

    if request.method == "POST":
        author_username = request.user.username
        post.delete()
        return redirect("blog:author_posts", username=author_username)

    return render(request, "blog/post_confirm_delete.html", {"post": post})
