"""Public, read-only brand pages for the Caromputer foundation."""

from django.http import Http404
from django.shortcuts import render

from .brands import BRANDS, BRANDS_BY_SLUG


def home(request):
    return render(request, "pages/home.html")


def brand_detail(request, slug):
    brand = BRANDS_BY_SLUG.get(slug)
    if brand is None:
        raise Http404("Brand not found")

    other_brands = tuple(item for item in BRANDS if item["slug"] != slug)
    context = {
        "brand": brand,
        "other_brands": other_brands,
    }
    return render(request, "pages/brand.html", context)
