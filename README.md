# Caromputer

**Cars. Computers. Your people.**

Caromputer is a worldwide community for people who live and breathe cars and
computers. It is the parent brand for nine focused sub-brands: four on the car
and design side, five on the computer side.

This repository is the Caromputer monorepo foundation. It contains a real,
deployable Django web app with accounts, public profiles, and a per-user blog,
plus shared design tokens and the product and architecture notes needed to
choose the next slice.

> Only Carender is an active external product codebase today; other verticals
> are brand placeholders. Auth + blog are the shared foundation layer.

---

## Vision

Car culture and computer culture are usually kept in separate rooms. In
practice, the same people build PCs, argue about chassis balance, sketch
interfaces, tune engines, and stay up too late reading spec sheets.

Caromputer brings those worlds under one roof:

- **One shared foundation** for accounts, profiles, writing, and future
  community tools.
- **Nine focused sub-brands** that keep their own voice, audience, and roadmap.
- **A worldwide, low-friction experience** that loads on ordinary hardware and
  unreliable connections, not only fast Wi-Fi and the latest phone.
- **An open foundation** that stays understandable as it grows.

English is the first user-facing language. Other languages, including Persian,
can follow once the content model is stable.

## Brand hierarchy

```text
Caromputer  (parent platform)
│
├── Car side
│   ├── Carender    — car design, renders, portfolio, future marketplace
│   ├── Carazyer    — car culture and enthusiast community
│   ├── Carbuilder  — manufacturers, makers, production side
│   └── Inder       — industrial design
│
└── Computer side
    ├── Gamler      — games and gaming
    ├── Harler      — hardware
    ├── Sofer       — software
    ├── Sier        — superintelligence and advanced AI discussion & learning
    └── Qumer       — quantum computing
```

Each sub-brand has a real route and a placeholder page. Carender's page clearly
states that the working product lives in its own repository for now and links
to it. The other eight are brand placeholders.

See [`docs/brands.md`](docs/brands.md) for the canonical brand map, accent
mapping, and copy rules.

## What exists today

- A clean monorepo layout under `apps/`, `packages/`, and `docs/`.
- A server-rendered **Django 5.2 LTS** web app under `apps/web/`.
- A landing page presenting Caromputer and all nine sub-brands.
- Placeholder routes for every sub-brand:
  `/carender/`, `/carazyer/`, `/carbuilder/`, `/inder/`, `/gamler/`,
  `/harler/`, `/sofer/`, `/sier/`, `/qumer/`.
- **Auth:** register, log in, and POST-only log out using Django's built-in
  auth with a custom registration form.
- **Profiles:** a public profile for every user with display name, short bio,
  optional website and social links, and join date. Owners can edit their own
  profile.
- **Blog:** logged-in users can create, edit, and delete their own posts.
  Posts have a title, Markdown body, publish date, and unique slug. Markdown is
  rendered on the server and sanitized with `nh3` before display. Public list,
  public detail, and per-author archive pages are included.
- **Site-wide navigation:** Home, Brands, Blog, and Log in / Register or
  Profile / Log out. The footer lists all nine sub-brands.
- Shared design tokens in `packages/design-tokens/`, loaded directly by the
  website with no build step.
- Minimal, non-runnable **client skeletons** under `clients/` for Android, iOS,
  Windows, and macOS. All four plan to use Flutter (Dart) and currently contain
  only a README, `pubspec.yaml`, and a placeholder `lib/main.dart`.
- A `/healthz/` endpoint for uptime checks.
- A Render blueprint with a managed PostgreSQL database.
- Tests covering pages, auth, profiles, blog permissions, Markdown
  sanitization, local-only assets, and the health check.

Deliberately **not** included in this slice:

- Comments, likes, reactions, follows, mentions, or notifications.
- Image or video uploads, avatars, or media storage.
- Marketplace, listings, payments, orders, or commissions.
- Courses, feeds, or real-time features.
- Any copy or merge of the Carender/CDSM feature set.
- Runnable client apps, client screens, or API calls; `clients/` holds only
  skeletons.

## How Carender fits

Carender is the car-design sub-brand in the Caromputer family. It already has a
working Django codebase in separate repositories:

- **Main / newer repository:** <https://github.com/Michaeldjangoer/cdsm>
- **Older repository:** <https://github.com/rookiecoderantony/cdsm>
- **Live demos (information only; cold starts can take roughly 30 seconds):**
  <https://cdsm.onrender.com> and <https://cdsm-2.onrender.com>

For this foundation, Carender is represented by a placeholder page, a link to
its repository, and a documented boundary. Nothing from the existing Carender
application has been copied or merged into this repository. Caromputer
accounts are not connected to Carender yet.

Before integrating Carender, the project needs an explicit decision about the
auth source of truth, URL strategy, data ownership, and deployment boundary.
The options and open questions are captured in
[`docs/carender.md`](docs/carender.md).

## Repository map

```text
tech-lovers/                  Repository slug; the product is Caromputer
├── apps/
│   └── web/                  Django web app (the only runnable app today)
│       ├── caromputer/       Settings, root URLs, WSGI/ASGI, health view
│       ├── pages/            Landing, brand directory, placeholder pages
│       ├── accounts/         Registration, login/logout, profiles
│       ├── blog/             Posts, Markdown rendering, author archives
│       └── static/           Local CSS and favicon; no external assets
├── clients/                  Non-runnable Flutter client skeletons
│   ├── android/              README + pubspec.yaml + placeholder main.dart
│   ├── ios/                  README + pubspec.yaml + placeholder main.dart
│   ├── windows/              README + pubspec.yaml + placeholder main.dart
│   └── macos/                README + pubspec.yaml + placeholder main.dart
├── packages/
│   ├── design-tokens/        Shared tokens (JSON + CSS custom properties)
│   └── shared-docs/          Future cross-client references
├── docs/                     Product, architecture, roadmap, integration docs
├── manage.py                 Root Django entry point
├── requirements.txt          Python runtime dependencies (pinned)
├── render.yaml               Render Blueprint for web + PostgreSQL
├── CONTRIBUTING.md
└── LICENSE                   MIT
```

More detail: [`docs/architecture.md`](docs/architecture.md).

## Quickstart

Requirements: Python 3.13 (tested; Django 5.2 LTS also supports Python 3.10+).
There is no Node.js or frontend build step.

```powershell
# From the repository root (PowerShell on Windows)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

macOS / Linux:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000/>.

Local development uses SQLite at `db.sqlite3` in the repository root. No
environment variables are required for local development. If your network is
slow or unstable, `python -m pip install --timeout 120 --retries 5 -r
requirements.txt` can help; see
[`docs/offline-development.md`](docs/offline-development.md).

### Create the first user and first blog post

**Through the website (recommended):**

1. Open <http://127.0.0.1:8000/accounts/register/>.
2. Choose a username, email, and password, then submit. You are logged in
   automatically and land on your public profile.
3. Click **Edit profile** to set your display name, bio, website, or social
   link.
4. Click **New post** (or go to <http://127.0.0.1:8000/blog/new/>), write a
   title and Markdown body, leave slug and publish date blank to publish now,
   and submit. Your post appears at `/blog/<slug>/` and on `/blog/`.

**Through the command line (optional):**

```powershell
# Create an account; a public profile is created automatically.
python manage.py createsuperuser

# Create a published post for that account.
python manage.py shell -c "from django.contrib.auth import get_user_model; from blog.models import Post; User = get_user_model(); user = User.objects.get(username='YOUR_USERNAME'); Post.objects.create(author=user, title='First post', body='Hello **Caromputer**.', slug='first-post')"
```

### Routes

| Path | Purpose |
| --- | --- |
| `/` | Landing page: vision, all nine brands, principles, project links |
| `/carender/` | Carender placeholder and link to its external repository |
| `/carazyer/` | Carazyer placeholder |
| `/carbuilder/` | Carbuilder placeholder |
| `/inder/` | Inder placeholder |
| `/gamler/` | Gamler placeholder |
| `/harler/` | Harler placeholder |
| `/sofer/` | Sofer placeholder |
| `/sier/` | Sier placeholder |
| `/qumer/` | Qumer placeholder |
| `/accounts/register/` | Create an account |
| `/accounts/login/` | Log in with username and password |
| `/accounts/logout/` | Log out (POST only; the nav uses a CSRF-protected form) |
| `/profile/` | Redirect to the logged-in user's public profile |
| `/profile/edit/` | Edit the logged-in user's own profile |
| `/u/<username>/` | Public profile with latest published posts |
| `/blog/` | Public list of published posts, latest first |
| `/blog/new/` | Create a post (login required) |
| `/blog/<slug>/` | Public post detail (author can preview scheduled posts) |
| `/blog/<slug>/edit/` | Edit own post (login required, owner only) |
| `/blog/<slug>/delete/` | Delete own post (login required, owner only) |
| `/blog/authors/<username>/` | Public per-author post archive |
| `/healthz/` | JSON health check: `{"status": "ok"}` |

### Models

- **`accounts.Profile`** — one-to-one with Django's built-in `User`:
  `display_name`, `bio` (up to 500 characters), optional `website_url` and
  `social_url`, `created_at`, `updated_at`. Join date is `user.date_joined`.
  A profile is created automatically for every new user.
- **`blog.Post`** — `author` (FK to `User`), `title`, unique `slug`, Markdown
  `body`, `published_at`, `created_at`, `updated_at`. Public lists and detail
  hide posts whose `published_at` is in the future; the author can still
  preview them. Slugs are generated from the title when left blank and get a
  numeric suffix on collision.

### Checks

```powershell
python manage.py check
python manage.py test
```

For a production-like static check:

```powershell
$env:DJANGO_DEBUG = "0"
$env:DJANGO_SECRET_KEY = "replace-with-a-long-random-value"
$env:DJANGO_ALLOWED_HOSTS = ".onrender.com,localhost,127.0.0.1"
$env:DJANGO_CSRF_TRUSTED_ORIGINS = "https://*.onrender.com"
python manage.py collectstatic --noinput
```

## Configuration

Settings are read from environment variables. No secrets belong in the
repository.

| Variable | Default | Notes |
| --- | --- | --- |
| `DJANGO_DEBUG` | `1` | Set to `0` in production. With `0`, a secret key and explicit hosts are required. |
| `DJANGO_SECRET_KEY` | Development-only fallback | Required when `DJANGO_DEBUG=0`. |
| `DJANGO_ALLOWED_HOSTS` | `localhost,127.0.0.1,[::1]` | Comma-separated hostnames. |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Empty | Comma-separated origins such as `https://example.onrender.com`. |
| `DATABASE_URL` | Unset (SQLite at `db.sqlite3`) | PostgreSQL connection string. Render supplies this from the managed database. |

## Deployment

`render.yaml` defines one Python web service and one PostgreSQL database:

- Build: `bash build.sh` (installs `requirements.txt`, runs `collectstatic
  --no-input`, then `migrate --noinput`)
- Start: `gunicorn --chdir apps/web --bind 0.0.0.0:$PORT
  caromputer.wsgi:application`
- Health check: `/healthz/`
- Environment: `DJANGO_DEBUG=0`, `PYTHON_VERSION=3.13.7`, a generated
  `DJANGO_SECRET_KEY`, `.onrender.com` host/origin allowances, and
  `DATABASE_URL` from `caromputer-db`.
- Database: `caromputer-db` (`free` plan). Free Render Postgres databases expire
  30 days after creation and can be upgraded from the Render dashboard if you
  need persistent storage beyond that; change `plan` in `render.yaml` to a paid
  tier such as `0.1c-256mb` instead if you want to avoid the expiry.

WhiteNoise serves collected, compressed static files in production; the
development server serves them directly. With `DJANGO_DEBUG=0`, the app also
trusts Render's forwarded HTTPS scheme, redirects HTTP to HTTPS, sets a
one-hour HSTS header, and marks session and CSRF cookies secure.

## Offline-friendly by default

The platform targets users on slow or unstable connections as a first-class
case, not an afterthought.

- **No external CDNs, fonts, trackers, or JavaScript frameworks.** Pages are
  HTML and CSS rendered by Django. Forms work without JavaScript.
- **System font stacks only**, so text appears immediately with no font
  downloads.
- **No build pipeline for the web app.** Design tokens are plain CSS custom
  properties loaded directly from `packages/design-tokens/`.
- **Local SVG favicon and CSS-only visuals.**
- **Server-rendered Markdown.** Blog bodies are converted to HTML and sanitized
  on the server; no client-side Markdown library is loaded.
- **Tests guard the baseline:** public pages and forms must not include script
  tags or known CDN URLs.

Details and rules for future clients: [`docs/offline-development.md`](docs/offline-development.md).

## Documentation

- [`docs/architecture.md`](docs/architecture.md) — monorepo layout, Django
  apps, models, auth, blog rendering, and how future apps should fit.
- [`docs/brands.md`](docs/brands.md) — brand hierarchy, naming, accent mapping,
  and placeholder scope.
- [`docs/carender.md`](docs/carender.md) — how Carender relates today,
  integration options, and the pending decision.
- [`docs/roadmap.md`](docs/roadmap.md) — current status, decision gate, and
  next slices.
- [`docs/offline-development.md`](docs/offline-development.md) — low-bandwidth
  constraints and local workflow.
- [`docs/decisions/README.md`](docs/decisions/README.md) — how to record the
  next architecture decision.
- [`packages/design-tokens/README.md`](packages/design-tokens/README.md) — token
  usage.

## Next step

The next product milestone is a decision: **shared auth with Carender or first
real content on Caromputer**. If shared auth is chosen, start with an ADR that
maps Carender's user model and URL/deployment boundary before writing integration
code. If content comes first, seed the blog and brand pages with real editorial
work while keeping the current scope guardrails.

For clients, the next step is the shared API contract and authentication
approach, followed by the first Flutter shell. The four `clients/` folders are
only skeletons until then.

## Contributing

Small, focused changes are welcome. Read
[`CONTRIBUTING.md`](CONTRIBUTING.md) before opening an issue or pull request.

## License

[MIT](LICENSE) © 2026 Caromputer contributors.
