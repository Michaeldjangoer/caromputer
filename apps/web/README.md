# Caromputer Web

The runnable Django web app for the Caromputer foundation.

## Run it

From the repository root:

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Open <http://127.0.0.1:8000/>. Local data is stored in SQLite at `db.sqlite3`
in the repository root.

## Layout

```text
apps/web/
├── caromputer/          Django project package
│   ├── settings.py      Environment-driven settings; SQLite or DATABASE_URL
│   ├── urls.py          Health check, blog, accounts, and pages
│   ├── views.py         /healthz/ view
│   ├── test_runner.py   Defaults `manage.py test` to pages, accounts, blog
│   ├── wsgi.py          Gunicorn entry point
│   └── asgi.py          Reserved for future realtime use
├── pages/               Landing and sub-brand placeholder app
│   ├── brands.py        Static presentation data for the nine sub-brands
│   ├── context_processors.py  Brand directory for nav and footer
│   ├── views.py         Landing and brand placeholder views
│   ├── urls.py          / and the nine sub-brand routes
│   ├── templates/pages/ Base shell, header, footer, home, brand, form fields
│   └── tests.py         Content, routing, local-assets, and health tests
├── accounts/            Auth and public profiles
│   ├── models.py        Profile (one-to-one with Django User)
│   ├── forms.py         RegisterForm, ProfileForm
│   ├── views.py         Register, login/logout, profile detail/edit
│   ├── urls.py          /accounts/*, /profile/*, /u/<username>/
│   ├── templates/accounts/
│   ├── migrations/
│   └── tests.py
├── blog/                Per-user Markdown blog
│   ├── models.py        Post, Markdown rendering, nh3 sanitization
│   ├── forms.py         PostForm with slug and publish-date handling
│   ├── views.py         Public list/detail/archive and owner-only writes
│   ├── urls.py          /blog/*
│   ├── templates/blog/
│   ├── migrations/
│   └── tests.py
└── static/web/          Site CSS and local SVG favicon
```

Shared tokens are loaded from `packages/design-tokens/` through
`STATICFILES_DIRS`; they are not duplicated here.

## Test and check

```powershell
python manage.py check
python manage.py test
```

The custom test runner lets plain `manage.py test` find the local apps even
though the Django project lives under `apps/web/`.

## What not to add here yet

Comments, likes, follows, notifications, uploads, marketplace features, or
copied Carender code. See [`docs/roadmap.md`](../../docs/roadmap.md) and
[`docs/carender.md`](../../docs/carender.md) for the current scope.
