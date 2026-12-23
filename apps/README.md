# Apps

Each runnable TechLovers client lives in its own folder here.

| Folder | Client | Status |
| --- | --- | --- |
| [`web/`](web/README.md) | Django website and future shared web product surface | Runnable |
| [`android/`](android/README.md) | Future Android client | Placeholder only |
| [`ios/`](ios/README.md) | Future iOS client | Placeholder only |
| [`macos/`](macos/README.md) | Future macOS client | Placeholder only |

## Rules

- Only `apps/web/` is runnable today. The root `manage.py` and
  `requirements.txt` belong to the web app.
- Do not scaffold a mobile or desktop client until the relevant vertical slice
  has an API and authentication contract that supports it.
- Client folders must stay free of shared design tokens; those belong in
  `packages/design-tokens/`.
- Keep each client independently runnable and document its commands in its own
  README when code is added.
- New backend capabilities usually start as Django apps inside `apps/web/`
  rather than as new top-level services. See
  [`docs/architecture.md`](../docs/architecture.md).
