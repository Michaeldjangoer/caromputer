# Apps

Each runnable Caromputer application lives in its own folder here.

| Folder | Client | Status |
| --- | --- | --- |
| [`web/`](web/README.md) | Django website and shared web foundation | Runnable |

Client skeletons are kept separately under [`clients/`](../clients/README.md)
for Android, iOS, Windows, and macOS. They are minimal placeholders, not
runnable apps yet.

## Rules

- Only `apps/web/` is runnable today. The root `manage.py` and
  `requirements.txt` belong to the web app.
- Do not add product client code to `apps/`; planned clients live in `clients/`
  until each one becomes a runnable project.
- Client folders must stay free of shared design tokens; those belong in
  `packages/design-tokens/`.
- Keep each app independently runnable and document its commands in its own
  README when code is added.
- New backend capabilities usually start as Django apps inside `apps/web/`
  rather than as new top-level services. See
  [`docs/architecture.md`](../docs/architecture.md).
