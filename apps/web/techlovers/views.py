"""Small infrastructure views that are not tied to a product sub-brand."""

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET


@csrf_exempt
@require_GET
def healthz(request):
    """Lightweight health check for Render and uptime monitors.

    The view is read-only; exempting it from CSRF keeps unsafe methods at 405
    instead of turning a probe mistake into a 403.
    """
    return JsonResponse({"status": "ok"})
