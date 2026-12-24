"""Test runner that knows the web app lives under ``apps/web``."""

from django.test.runner import DiscoverRunner as DjangoDiscoverRunner


class DiscoverRunner(DjangoDiscoverRunner):
    """Default to the local apps when ``manage.py test`` gets no labels."""

    def build_suite(self, test_labels=None, **kwargs):
        if not test_labels:
            test_labels = ["pages", "accounts", "blog"]
        return super().build_suite(test_labels=test_labels, **kwargs)
