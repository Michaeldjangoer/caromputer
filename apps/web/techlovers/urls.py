"""Root URL configuration for TechLovers."""

from django.urls import include, path

from .views import healthz

urlpatterns = [
    path("healthz/", healthz, name="health"),
    path("", include("pages.urls")),
]
