"""Template context shared by every page shell."""

from .brands import BRANDS


def brand_directory(request):
    """Expose the static sub-brand directory to navigation and footers."""
    return {"brands": BRANDS}
