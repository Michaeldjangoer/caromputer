"""Public, read-only pages for the TechLovers foundation."""

from django.http import Http404
from django.shortcuts import render

from .brands import BRANDS, BRANDS_BY_SLUG


def home(request):
    return render(request, "pages/home.html", {"brands": BRANDS})


def brand_detail(request, slug):
    brand = BRANDS_BY_SLUG.get(slug)
    if brand is None:
        raise Http404("Brand not found")

    other_brands = tuple(item for item in BRANDS if item["slug"] != slug)
    context = {
        "brand": brand,
        "brands": BRANDS,
        "other_brands": other_brands,
    }
    return render(request, "pages/brand.html", context)
