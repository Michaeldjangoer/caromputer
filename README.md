# TechLovers

**Cars. Computers. Your people.**

TechLovers is a worldwide social platform being built for people who live and
breathe cars and computers. It is a parent brand for focused communities:
places to share work, swap knowledge, and follow the machines we take
personally.

This repository is the new monorepo foundation for the platform. It currently
contains a real, deployable Django web stub, shared design tokens, and the
product and architecture notes needed to choose the next vertical slice. It
does **not** yet contain accounts, feeds, marketplaces, or a merged Carender
application.

---

## Vision

Car culture and computer culture are usually kept in separate rooms. In
practice, the same people build PCs, argue about chassis balance, sketch
interfaces, tune engines, and stay up too late reading spec sheets.

TechLovers brings those worlds under one roof:

- **One shared platform** for identity, profiles, discovery, and community
  tools when they are ready.
- **Focused sub-brands** that keep their own voice, audience, and roadmap.
- **A worldwide, low-friction experience** that loads on ordinary hardware and
  unreliable connections, not only fast Wi-Fi and the latest phone.
- **An open foundation** that stays understandable as it grows.

English is the first user-facing language. Other languages, including Persian,
can follow once the content model is stable.

## Brand hierarchy

```text
TechLovers  (parent platform)
├── Manufacturers  — companies, engineering, and how machines are made
├── IndeSome       — industrial design, process, and portfolios
├── AutoLovers     — car culture, builds, driving, and local communities
└── Carender       — car design social, portfolio, and future marketplace
```

The sub-brand names and directions are established for this foundation. Their
product logic is intentionally **not** implemented yet. Each one has a static
placeholder page on the website that explains what belongs there later.

See [`docs/brands.md`](docs/brands.md) for the canonical brand map and copy
rules.

## What exists today

- A clean monorepo layout under `apps/`, `packages/`, and `docs/`.
- A server-rendered **Django 5.2 LTS** web app under `apps/web/`.
- A landing page introducing TechLovers and all four sub-brands.
- Real placeholder routes for each sub-brand:
  `/manufacturers/`, `/indesome/`, `/autolovers/`, `/carender/`.
- A `/healthz/` endpoint for uptime checks.
- Shared design tokens in `packages/design-tokens/`, loaded directly by the
  website with no build step.
- Nine focused tests covering page content, brand routes, local-only assets,
  and the health check.
- Documentation for architecture, Carender's boundary, offline-friendly
  choices, and the next vertical slice.
- A Render blueprint for deploying the web service.

Deliberately **not** included yet:

- Authentication, user profiles, or a database schema.
- Social feeds, posts, comments, reactions, messaging, or notifications.
- Marketplace, payments, listings, or ordering.
- Android, iOS, or macOS client code.
- Any copy or merge of the Carender/CDSM feature set.

## How Carender fits

Carender is the car-design sub-brand in the TechLovers family. It already has a
working Django codebase in separate repositories:

- **Main / newer repository:** <https://github.com/Michaeldjangoer/cdsm>
- **Older repository:** <https://github.com/rookiecoderantony/cdsm>
- **Live demos (information only; cold starts can take ~30 seconds):**
  <https://cdsm.onrender.com> and <https://cdsm-2.onrender.com>

For this foundation, Carender is represented by a placeholder page and a
documented boundary. Nothing from the existing Carender application has been
copied or merged into this repository.

Before integrating Carender, the project needs an explicit decision about the
auth source of truth, URL strategy, data ownership, and deployment boundary.
The options and open questions are captured in
[`docs/carender.md`](docs/carender.md).

## Repository map

```text
tech-lovers/
├── apps/
│   ├── web/                  Django web app (the only runnable app today)
│   │   ├── techlovers/       Settings, root URLs, WSGI/ASGI entry points
│   │   ├── pages/            Static landing and sub-brand placeholder views
│   │   └── static/           Local CSS and favicon; no external assets
│   ├── android/              Future client placeholder
│   ├── ios/                  Future client placeholder
│   └── macos/                Future client placeholder
├── packages/
│   ├── design-tokens/        Shared tokens (JSON + CSS custom properties)
│   └── shared-docs/          Future cross-client references
├── docs/                     Product, architecture, roadmap, and integration docs
├── manage.py                 Root Django entry point
├── requirements.txt          Python runtime dependencies (pinned)
├── render.yaml               Render Blueprint for the web service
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
python manage.py runserver
```

macOS / Linux:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py runserver
```

Open <http://127.0.0.1:8000/>.

No `migrate` step is needed yet because the foundation has no database models.
If your network is slow or unstable, `python -m pip install --timeout 120
--retries 5 -r requirements.txt` can help; see
[`docs/offline-development.md`](docs/offline-development.md).

### Routes

| Path | Purpose |
| --- | --- |
| `/` | Landing page: vision, brands, principles, project links |
| `/manufacturers/` | Manufacturers placeholder |
| `/indesome/` | IndeSome placeholder |
| `/autolovers/` | AutoLovers placeholder |
| `/carender/` | Carender placeholder and link to its existing repository |
| `/healthz/` | JSON health check: `{"status": "ok"}` |

### Checks

```powershell
python manage.py check
python manage.py test
```

For a production-like static check:

```powershell
$env:DJANGO_DEBUG = "0"
$env:DJANGO_SECRET_KEY = "replace-with-a-long-random-value"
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

## Deployment

`render.yaml` defines a single Python web service:

- Build: `pip install -r requirements.txt && python manage.py collectstatic --no-input`
- Start: `gunicorn --chdir apps/web techlovers.wsgi:application`
- Health check: `/healthz/`
- Environment: `DJANGO_DEBUG=0`, a generated `DJANGO_SECRET_KEY`, and
  `.onrender.com` host/origin allowances.

WhiteNoise serves collected, compressed static files in production; the
development server serves them directly. With `DJANGO_DEBUG=0`, the app also
trusts Render's forwarded HTTPS scheme, redirects HTTP to HTTPS, sets a
one-hour HSTS header, and marks CSRF cookies secure. See the Render Blueprint
for the exact values.

## Offline-friendly by default

The platform targets users on slow or unstable connections as a first-class
case, not an afterthought.

- **No external CDNs, fonts, trackers, or JavaScript frameworks.** Pages are
  HTML and CSS rendered by Django.
- **System font stacks only**, so text appears immediately with no font
  downloads.
- **No build pipeline for the web app.** Design tokens are plain CSS custom
  properties loaded directly from `packages/design-tokens/`.
- **Local SVG favicon and CSS-only visuals.**
- **Server-rendered content** that works without client-side hydration.
- **Tests guard the baseline:** the landing and brand pages must not include
  script tags or known CDN URLs.

Details and rules for future clients: [`docs/offline-development.md`](docs/offline-development.md).

## Documentation

- [`docs/architecture.md`](docs/architecture.md) — monorepo layout, Django
  boundaries, and how future apps should fit.
- [`docs/brands.md`](docs/brands.md) — brand hierarchy, naming, and placeholder
  scope.
- [`docs/carender.md`](docs/carender.md) — how Carender relates today,
  integration options, and the pending decision.
- [`docs/roadmap.md`](docs/roadmap.md) — near-term scope, decision gate, and the
  recommended next vertical slice.
- [`docs/offline-development.md`](docs/offline-development.md) — low-bandwidth
  constraints and local workflow.
- [`packages/design-tokens/README.md`](packages/design-tokens/README.md) — token
  usage.

## Next step

The next milestone is a short decision: **shared auth or Carender integration
first**. The recommended first feature slice after that decision is a narrow
identity and profile shell for the web app: sign up, log in, log out, and a
minimal profile with a display name and primary brand interest. It is scoped in
[`docs/roadmap.md`](docs/roadmap.md) and is not implemented yet.

## Contributing

Small, focused changes are welcome. Read
[`CONTRIBUTING.md`](CONTRIBUTING.md) before opening an issue or pull request.

## License

[MIT](LICENSE) © 2026 TechLovers contributors.
