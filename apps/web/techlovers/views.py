"""Small infrastructure views that are not tied to a product sub-brand."""

from django.http import JsonResponse
from django.views.decorators.http import require_GET


@require_GET
def healthz(request):
    """Lightweight health check for Render and uptime monitors."""
    return JsonResponse({"status": "ok"})
