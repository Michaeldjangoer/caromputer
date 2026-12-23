# Contributing to TechLovers

Thanks for helping build TechLovers. This repository is in its foundation
stage, so small, focused changes are more useful than large speculative ones.

## Before you start

- Read the [README](README.md) and the documents in [`docs/`](docs/).
- Check whether your idea belongs to the shared platform, a specific sub-brand,
  or the separate Carender application. Do not copy Carender's feature set
  into this repository without an explicit integration decision.
- Keep pull requests narrow. One concern per pull request is ideal.

## Local setup

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS / Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py runserver
```

Run the checks before committing:

```bash
python manage.py check
python manage.py test
```

## Ways to contribute

- **Brand placeholder pages:** improve clarity and accessibility without
  inventing product features that have not been agreed.
- **Documentation:** sharpen the vision, architecture notes, or brand map.
- **Shared foundations:** design tokens, small reusable assets, and offline-
  friendly tooling.
- **Future vertical slices:** only after an issue or maintainer decision
  defines the scope.

## Engineering guidelines

- **Keep the stack boring.** The current web foundation is server-rendered
  Django with plain CSS. Discuss new frameworks or services before adding them.
- **Design for unreliable networks.** Do not add CDN-hosted fonts, scripts,
  styles, or essential images. Prefer local assets, system fonts, and graceful
  fallbacks.
- **English first.** User-facing copy starts in English; Persian and other
  localizations can follow once the content model is stable.
- **No secrets in git.** Use environment variables and commit only safe
  examples such as `.env.example`.
- **Protect the boundaries.** Sub-brands share the TechLovers shell and design
  language, but Carender's existing Django code stays in its own repository
  until an integration plan is accepted.
- **Accessibility is part of done.** Use semantic HTML, visible focus states,
  sufficient contrast, and reduced-motion fallbacks.

## Commits and branches

- Branch from `main`, for example `docs/brand-map` or `feat/web-health-check`.
- Write imperative commit messages with a clear scope:
  - `feat(web): ...`
  - `fix(web): ...`
  - `docs: ...`
  - `chore: ...`
- Keep commits small and reviewable. Do not mix formatting-only churn with
  behavior changes.
- Open a pull request with a short summary and the commands you ran to verify
  the change.

## Questions and decisions

If a change affects the product hierarchy, shared authentication, data
ownership, or the Carender boundary, write it down in `docs/` first and ask a
maintainer to confirm the direction. A short decision note is better than an
implicit assumption.
