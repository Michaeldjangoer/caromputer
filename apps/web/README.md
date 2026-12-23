# TechLovers Web

The runnable Django web app for the TechLovers foundation.

## Run it

From the repository root:

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

Open <http://127.0.0.1:8000/>. No migration step is needed yet.

## Layout

```text
apps/web/
├── techlovers/          Django project package
│   ├── settings.py      Environment-driven settings; no database yet
│   ├── urls.py          Health check plus pages include
│   ├── views.py         /healthz/ view
│   ├── test_runner.py   Defaults `manage.py test` to the pages app
│   ├── wsgi.py          Gunicorn entry point
│   └── asgi.py          Reserved for future realtime use
├── pages/               Read-only placeholder app
│   ├── brands.py        Static presentation data for the four sub-brands
│   ├── views.py         Landing and brand placeholder views
│   ├── urls.py          /, /manufacturers/, /indesome/, /autolovers/, /carender/
│   ├── templates/pages/ Base shell, header, footer, home, and brand templates
│   └── tests.py         Content, routing, local-assets, and health tests
└── static/web/          Site CSS and local SVG favicon
```

Shared tokens are loaded from `packages/design-tokens/` through
`STATICFILES_DIRS`; they are not duplicated here.

## Test and check

```powershell
python manage.py check
python manage.py test
```

The custom test runner lets plain `manage.py test` find the `pages` app even
though the Django project lives under `apps/web/`.

## What not to add here yet

Authentication, feeds, marketplace features, or copied Carender code. See
[`docs/roadmap.md`](../../docs/roadmap.md) and
[`docs/carender.md`](../../docs/carender.md) for the current scope.
