"""ASGI entry point reserved for future realtime features."""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "techlovers.settings")

application = get_asgi_application()
