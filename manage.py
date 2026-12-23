#!/usr/bin/env python
"""Django management entry point for the TechLovers web app."""

import os
import sys
from pathlib import Path


def main():
    repo_root = Path(__file__).resolve().parent
    web_root = repo_root / "apps" / "web"
    sys.path.insert(0, str(web_root))

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "techlovers.settings")

    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
