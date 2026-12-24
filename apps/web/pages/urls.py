from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path(
        "carender/",
        views.brand_detail,
        {"slug": "carender"},
        name="brand-carender",
    ),
    path(
        "carazyer/",
        views.brand_detail,
        {"slug": "carazyer"},
        name="brand-carazyer",
    ),
    path(
        "carbuilder/",
        views.brand_detail,
        {"slug": "carbuilder"},
        name="brand-carbuilder",
    ),
    path(
        "inder/",
        views.brand_detail,
        {"slug": "inder"},
        name="brand-inder",
    ),
    path(
        "gamler/",
        views.brand_detail,
        {"slug": "gamler"},
        name="brand-gamler",
    ),
    path(
        "harler/",
        views.brand_detail,
        {"slug": "harler"},
        name="brand-harler",
    ),
    path(
        "sofer/",
        views.brand_detail,
        {"slug": "sofer"},
        name="brand-sofer",
    ),
    path(
        "sier/",
        views.brand_detail,
        {"slug": "sier"},
        name="brand-sier",
    ),
    path(
        "qumer/",
        views.brand_detail,
        {"slug": "qumer"},
        name="brand-qumer",
    ),
]
