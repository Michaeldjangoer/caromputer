"""Root URL configuration for Caromputer."""

from django.urls import include, path

from .views import healthz

urlpatterns = [
    path("healthz/", healthz, name="health"),
    path("blog/", include("blog.urls")),
    path("", include("accounts.urls")),
    path("", include("pages.urls")),
]
