from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path(
        "manufacturers/",
        views.brand_detail,
        {"slug": "manufacturers"},
        name="brand-manufacturers",
    ),
    path(
        "indesome/",
        views.brand_detail,
        {"slug": "indesome"},
        name="brand-indesome",
    ),
    path(
        "autolovers/",
        views.brand_detail,
        {"slug": "autolovers"},
        name="brand-autolovers",
    ),
    path(
        "carender/",
        views.brand_detail,
        {"slug": "carender"},
        name="brand-carender",
    ),
]
