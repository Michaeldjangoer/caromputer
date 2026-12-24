# Offline-Friendly Development

Caromputer assumes some visitors will be on slow, unstable, or expensive
connections. The foundation is therefore built to make as few network requests
as possible and to avoid build tooling that depends on a healthy connection.

## Rules for the web app

1. **No external requests.** Do not load fonts, CSS, JavaScript, analytics, or
   essential images from third-party CDNs. The website should render completely
   offline once its own files are served.
2. **System fonts only.** `packages/design-tokens/tokens.css` defines display,
   body, and monospace stacks from fonts normally present on the operating
   system. There are no web font downloads.
3. **Server-rendered HTML first.** Pages should be useful before any client-side
   code runs. JavaScript is not required for navigation, reading, forms,
   registration, login, profile editing, or blog writing.
4. **No frontend build step.** The site uses Django templates and handwritten
   CSS. Design tokens are loaded from `packages/design-tokens/` through
   Django's static files configuration.
5. **Small, local assets.** The only image in the foundation is a local SVG
   favicon. CSS gradients, borders, and text supply the visual identity.
6. **Server-side Markdown.** Blog bodies are stored as Markdown, converted to
   HTML with the Python `markdown` package, and sanitized with `nh3` on the
   server. No client-side Markdown parser or syntax highlighter is loaded.
7. **Vendor before adding libraries.** If a future slice truly needs a
   JavaScript or CSS library, pin a small version, keep it in the repository,
   and record why it is needed. Do not link to a public CDN.
8. **Serve compressed static files in production.** WhiteNoise handles
   compressed and hashed static files after `collectstatic`.
9. **Do not rely on cutting-edge CSS for comprehension.** The brand and page
   heroes use `color-mix()` for a subtle background wash, with a plain
   `background-color` fallback declared first. Content and layout work without
   it.

The test suite includes guard rails: public pages and forms are checked for the
absence of `<script>` tags and common CDN hostnames.

## Fonts

The display stack prefers narrow/condensed system faces and falls back through
common alternatives:

```css
"Arial Narrow", "Liberation Sans Narrow", "Helvetica Neue Condensed", Impact,
"Helvetica Neue", sans-serif
```

Body copy uses the operating system UI font stack; labels use a monospace
stack. Slight visual differences between Windows, macOS, and Linux are expected
and acceptable. No font files are downloaded.

## Working on an unstable connection

- Install dependencies once into a local virtual environment:

  ```powershell
  python -m venv .venv
  .\.venv\Scripts\python.exe -m pip install --timeout 120 --retries 5 -r requirements.txt
  ```

- If PyPI is slow, configure a trusted local mirror with pip's `--index-url`
  or `PIP_INDEX_URL`; do not commit mirror credentials.
- Once installed, running the site, migrations, and tests needs no network
  access:

  ```powershell
  .\.venv\Scripts\python.exe manage.py migrate
  .\.venv\Scripts\python.exe manage.py runserver
  .\.venv\Scripts\python.exe manage.py test
  ```

- The website itself opens at `http://127.0.0.1:8000/` with no external
  requests. Fonts, CSS, and the favicon are all served by Django.
- Local data lives in SQLite at `db.sqlite3`; no database server is needed for
  development.
- Python packages can be cached with `pip cache` or downloaded as wheels on a
  connected machine for offline installation (`pip install --no-index
  --find-links wheels/ -r requirements.txt`).

## Render notes

- The public demos for the existing Carender app can take roughly 30 seconds to
  wake after inactivity. Do not treat a slow first response as a bug in the
  Caromputer foundation.
- The Caromputer Render service has a `/healthz/` endpoint for checks. It uses
  a managed PostgreSQL database; the build runs migrations before the service
  starts.
- Static files are served by WhiteNoise from the same service, so there is no
  separate CDN or asset host to wait for.

## Future client guidelines

Before adding Android, iOS, Windows, or macOS code to the skeletons under
`clients/`, apply the same constraints:

- bundle fonts and icons in the app rather than fetching them at startup;
- cache API responses and show useful offline/error states;
- keep first launch useful on a 2G/3G-class connection;
- consume `packages/design-tokens/tokens.json` to keep colors and spacing in
  sync;
- do not introduce a telemetry SDK by default.
