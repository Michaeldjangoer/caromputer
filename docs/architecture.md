# Architecture

This document describes the Caromputer foundation as it exists today and the
rules for growing it without turning the monorepo into a pile of premature
abstractions.

## Context

Caromputer is a parent platform with nine sub-brands and a long-term need for
web, Android, iOS, Windows, and macOS clients. It also has a working, separate
Django application called Carender. The foundation therefore has two jobs:

1. Give the shared brand and future clients a clean home.
2. Ship a real, deployable shared layer now: accounts, public profiles, and a
   per-user blog.

## Principles

1. **Modular monolith first.** Features start as focused Django apps inside
   `apps/web/` until there is a concrete reason to split them out.
2. **Server-rendered by default.** HTML from Django and plain CSS are enough
   until a specific interaction proves otherwise. Forms work without
   JavaScript.
3. **Clear ownership.** Shared primitives live in `packages/`; product
   behaviour lives in an owning app; decisions and integration notes live in
   `docs/`.
4. **Local assets only.** No CDN-hosted fonts, scripts, styles, or essential
   images.
5. **Boring, pinned dependencies.** The runtime file contains Django 5.2 LTS,
   gunicorn, WhiteNoise, `dj-database-url`, `psycopg`, Markdown, and `nh3`.
   New dependencies need a reason.
6. **Do not merge Carender by accident.** Its existing application stays in its
   own repository until an explicit integration decision is accepted.

## Repository layout

| Path | Responsibility | Status |
| --- | --- | --- |
| `apps/web/` | The public website and shared web foundation | Runnable |
| `clients/android/` | Future Flutter Android client | Initial skeleton only |
| `clients/ios/` | Future Flutter iOS client | Initial skeleton only |
| `clients/windows/` | Future Flutter Windows desktop client | Initial skeleton only |
| `clients/macos/` | Future Flutter macOS desktop client | Initial skeleton only |
| `packages/design-tokens/` | Shared colors, type stacks, spacing, motion, and brand accent classes | Active |
| `packages/shared-docs/` | Future cross-client references such as API conventions and glossaries | Placeholder README only |
| `docs/` | Architecture, brand map, integration notes, roadmap, and workflow docs | Active |

The [root `README.md`](../README.md) shows the full tree.

## Current web request flow

- `manage.py` at the repository root adds `apps/web/` to `sys.path` and sets
  `DJANGO_SETTINGS_MODULE=caromputer.settings`. This keeps local commands simple
  without hiding the app under a deep path.
- `apps/web/caromputer/` is the Django project package: settings, root URLs,
  WSGI/ASGI entry points, the health view, and the small test-runner override.
- `apps/web/pages/` is a read-only Django app. It owns:
  - `brands.py`, a static tuple of presentation data for the nine sub-brands;
  - `context_processors.py`, which exposes the brand directory to every page
    shell for navigation and the footer;
  - views for the landing page and each placeholder route;
  - templates and tests.
- `apps/web/accounts/` owns registration, login/logout, and public profiles.
- `apps/web/blog/` owns posts, Markdown rendering/sanitization, and author
  archives.
- `apps/web/static/` holds the site stylesheet and local SVG favicon.
- `packages/design-tokens/tokens.css` is included in `STATICFILES_DIRS`, so the
  website loads shared tokens directly with no copy or build step.
- `packages/design-tokens/tokens.json` is the machine-readable companion for
  future clients and tooling. In this phase it is maintained by hand alongside
  `tokens.css`.

## Data model

Django's built-in `auth.User` is the account model. Two local models extend it:

### `accounts.Profile`

- One-to-one with `User` (`related_name="profile"`).
- `display_name` (up to 80 characters), `bio` (up to 500 characters), optional
  `website_url` and `social_url`, `created_at`, `updated_at`.
- A `post_save` signal creates a profile for every new user, including users
  created by `createsuperuser`. Views also use `get_or_create` as a safety net
  for any pre-existing user without a profile.
- Join date is `user.date_joined`; the public profile shows it as "Joined".

### `blog.Post`

- `author` FK to `User` (`related_name="posts"`), `title`, unique `slug`,
  Markdown `body`, `published_at`, `created_at`, `updated_at`.
- Ordering is `-published_at`, `-pk`.
- A blank slug is generated from the title with a numeric suffix on collision.
  A custom slug is normalized with `slugify` and checked for uniqueness in the
  form.
- Public lists, public detail, and public profile excerpts only include posts
  with `published_at <= now`. The author can preview a future post at its
  detail URL and sees it marked "Scheduled" in their own author archive.
- `rendered_body` converts Markdown with `markdown` (`extra`, `sane_lists`,
  `nl2br`) and sanitizes the HTML with `nh3`. Allowed tags are a conservative
  article set; scripts, styles, images, event handlers, and unsafe URL schemes
  are removed. Links receive `rel="noopener noreferrer"`.

## Auth and permissions

- Registration uses a custom `UserCreationForm` subclass with required,
  case-insensitively unique username and email. Django's standard password
  validators are enabled.
- Login uses Django's `LoginView` with username + password. Logout uses
  `LogoutView` and is POST-only; the site navigation submits a CSRF-protected
  form.
- `LOGIN_URL` is `/accounts/login/`; `LOGIN_REDIRECT_URL` is `/profile/`, which
  redirects to the member's public profile.
- Profile editing requires login and always edits `request.user`'s own profile.
- Blog create/edit/delete require login. Edit and delete look up the post by
  both slug and `author=request.user`, so another member gets a 404.
- CSRF middleware is enabled globally. All write actions are POST forms with
  CSRF tokens.

## Database and deployment

- Local development uses SQLite at `db.sqlite3` in the repository root.
- If `DATABASE_URL` is set, `dj-database-url` parses it for PostgreSQL
  (`psycopg` is installed). Render supplies this from the managed database in
  `render.yaml`.
- The web app runs as one Render web service using gunicorn and WhiteNoise.
  There is no persistent disk and no media storage; SQLite is not used for
  production data.
- The Render build installs dependencies, runs `collectstatic`, and runs
  `migrate`. The start command is
  `gunicorn --chdir apps/web caromputer.wsgi:application`.
- Production settings are configured through environment variables documented
  in the README. Static files are collected into `apps/web/staticfiles/` during
  the build and served by WhiteNoise with hashed names.

## Growing the web app

Prefer this order of operations:

1. Put a new capability in a small Django app under `apps/web/`, for example
   `community` when a sub-brand gets real features.
2. Keep templates, static files, tests, and migrations inside that app.
3. Reuse `packages/design-tokens/tokens.css` and the shared page shell rather
   than cloning colors and spacing.
4. Extract a separate service or package only when another client or service
   must consume it independently, or when deployment scaling requires it.

Avoid creating empty Django apps in advance. The nine brand routes currently
share one view because they are static placeholders; they do not need nine
apps yet.

## Future clients

`clients/android/`, `clients/ios/`, `clients/windows/`, and `clients/macos/`
are initial skeletons so the repository shape and one stack direction are
clear. **Flutter (Dart)** is the chosen target stack for all four, with thin
platform-specific code only where a platform genuinely needs it. See
[`clients/README.md`](../clients/README.md).

Each folder currently contains only a README, a placeholder `pubspec.yaml`, and
a placeholder `lib/main.dart`. No platform runners, dependencies, screens, or
API calls exist yet. Before real code lands, the project should have:

- a stable, documented, versioned JSON API contract in `apps/web/`;
- an authentication approach that works for mobile and desktop clients;
- version, bundle identifier, signing, and release decisions for each platform;
- a plan for consuming `packages/design-tokens/tokens.json` without drifting
  from the CSS values.

Until then, these folders intentionally stay non-runnable.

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
- a placeholder page at `/carender/` that clearly says the working product
  lives in its own repository for now;
- a link to the existing main repository from that page;
- documented in [`carender.md`](carender.md).

There is no shared session, shared database, copied template, reverse proxy, or
imported source file. Caromputer accounts and blog posts are not connected to
Carender. Any integration would require a decision record first.

## Decisions in force

| Decision | Status |
| --- | --- |
| Parent brand is Caromputer with nine sub-brands across car and computer sides | Accepted |
| Web stack is Django 5.2 LTS with server-rendered templates and plain CSS | Accepted |
| Auth + blog are the shared foundation layer; no comments, likes, uploads, marketplace, or social graph in this slice | Accepted |
| Design tokens are plain CSS/JSON with no build step | Accepted |
| Carender stays independent and is linked, not merged | Accepted pending ADR-001 |
| Shared auth with Carender vs. first real content | **Open — the next decision** |
