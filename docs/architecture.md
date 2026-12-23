# Architecture

This document describes the foundation as it exists today and the rules for
growing it without turning the monorepo into a pile of premature abstractions.

## Context

TechLovers is a parent platform with four sub-brands and a long-term need for
web, Android, iOS, and macOS clients. It also has a working, separate Django
application called Carender. The foundation therefore has two jobs:

1. Give the shared brand and future clients a clean home.
2. Ship something real and deployable now without guessing at product logic.

## Principles

1. **Modular monolith first.** Features start as focused Django apps inside
   `apps/web/` until there is a concrete reason to split them out.
2. **Server-rendered by default.** HTML from Django and plain CSS are enough
   until a specific interaction proves otherwise.
3. **Clear ownership.** Shared primitives live in `packages/`; product
   behaviour lives in an owning app; decisions and integration notes live in
   `docs/`.
4. **Local assets only.** No CDN-hosted fonts, scripts, styles, or essential
   images.
5. **Boring, pinned dependencies.** The runtime file currently contains Django
   5.2 LTS, gunicorn, and WhiteNoise. New dependencies need a reason.
6. **Do not merge Carender by accident.** Its existing application stays in its
   own repository until an explicit integration decision is accepted.

## Repository layout

| Path | Responsibility | Status |
| --- | --- | --- |
| `apps/web/` | The public website and future shared web product surface | Runnable |
| `apps/android/` | Future Android client | Placeholder README only |
| `apps/ios/` | Future iOS client | Placeholder README only |
| `apps/macos/` | Future macOS client | Placeholder README only |
| `packages/design-tokens/` | Shared colors, type stacks, spacing, motion, and brand accent classes | Active |
| `packages/shared-docs/` | Future cross-client references such as API conventions and glossaries | Placeholder README only |
| `docs/` | Architecture, brand map, integration notes, roadmap, and workflow docs | Active |

The [root `README.md`](../README.md) shows the full tree.

## Current web request flow

- `manage.py` at the repository root adds `apps/web/` to `sys.path` and sets
  `DJANGO_SETTINGS_MODULE=techlovers.settings`. This keeps local commands simple
  without hiding the app under a deep path.
- `apps/web/techlovers/` is the Django project package: settings, root URLs,
  WSGI/ASGI entry points, the health view, and the small test-runner override.
- `apps/web/pages/` is a read-only Django app. It owns:
  - `brands.py`, a static tuple of presentation data for the four sub-brands;
  - views for the landing page and each placeholder route;
  - templates and tests.
- `apps/web/static/` holds the site stylesheet and local SVG favicon.
- `packages/design-tokens/tokens.css` is included in `STATICFILES_DIRS`, so the
  website loads shared tokens directly with no copy or build step.
- `packages/design-tokens/tokens.json` is the machine-readable companion for
  future clients and tooling. In this phase it is maintained by hand alongside
  `tokens.css`.

### Deliberately absent pieces

- **No database configuration.** `DATABASES` is empty and there are no models.
  Nothing needs `migrate` yet.
- **No auth, admin, sessions, or messages apps.** These arrive with the
  identity vertical slice, not before.
- **No JavaScript.** The pages work with HTML and CSS alone.
- **No client-side router or SPA shell.** The site is ordinary Django views.

When the first database-backed feature lands, it should add only the Django
apps it actually needs, configure one database (likely PostgreSQL on Render),
and document the migration path.

## Growing the web app

Prefer this order of operations:

1. Put a new capability in a small Django app under `apps/web/`, for example
   `accounts` when shared identity is approved.
2. Keep templates, static files, tests, and migrations inside that app.
3. Reuse `packages/design-tokens/tokens.css` and the shared page shell rather
   than cloning colors and spacing.
4. Extract a separate service or package only when another client or service
   must consume it independently, or when deployment scaling requires it.

Avoid creating empty Django apps in advance. The four brand routes currently
share one view because they are static placeholders; they do not need four
apps yet.

## Future clients

`apps/android/`, `apps/ios/`, and `apps/macos/` are placeholders so the
repository shape is clear. No client scaffolding is chosen yet. Before code
lands in one of them, the project should have:

- a stable, documented API contract for the feature being built;
- an authentication approach that works for native clients;
- a decision on whether native apps are fully native, cross-platform, or a
  thin wrapper around shared web flows;
- a plan for consuming `packages/design-tokens/tokens.json` without drifting
  from the CSS values.

Until then, these folders intentionally contain only short README files.

## Shared packages

- **`packages/design-tokens/`** — colors, fonts, type scale, spacing, layout,
  radii, motion, and sub-brand accent classes. The CSS file is the live source
  for the website; the JSON file mirrors it for future consumers. Keep both in
  sync in the same change.
- **`packages/shared-docs/`** — reserved for references that more than one
  client needs. Platform-wide decisions stay in `docs/`.

Do not put Django models, importable product logic, or build tooling in
`packages/` yet. There is no consumer that justifies it.

## Carender boundary

Carender has its own working Django codebase in separate repositories. In this
repository it is:

- a brand in the directory;
- a static placeholder page at `/carender/`;
- a link to the existing main repository from that page;
- documented in [`carender.md`](carender.md).

There is no shared session, shared database, copied template, reverse proxy, or
imported source file. Any of those would require a decision record first.

## Deployment

The web app is designed to run as one stateless Render web service using
gunicorn and WhiteNoise. There is no persistent disk. SQLite is not used for
production data. When accounts arrive, add a managed PostgreSQL database
rather than writing to the ephemeral filesystem.

Production settings are configured through environment variables documented in
the README. Static files are collected into `apps/web/staticfiles/` during the
build and served by WhiteNoise with hashed names.

## Decisions in force

| Decision | Status |
| --- | --- |
| Web stack is Django 5.2 LTS with server-rendered templates and plain CSS | Accepted for the foundation |
| No authentication, database models, marketplace, or social features in this session | Accepted for the foundation |
| Design tokens are plain CSS/JSON with no build step | Accepted for the foundation |
| Carender stays independent and is linked, not merged | Accepted pending ADR-001 |
| Shared identity vs. Carender-first integration | **Open — the next decision** |
