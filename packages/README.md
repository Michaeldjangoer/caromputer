# Packages

Shared, client-agnostic building blocks live here.

| Package | Purpose | Status |
| --- | --- | --- |
| [`design-tokens/`](design-tokens/README.md) | Shared colors, type, spacing, layout, motion, and brand accents | Active |
| [`shared-docs/`](shared-docs/README.md) | Future references consumed by more than one client | Placeholder only |

## Rules

- A package must have at least one real consumer before it is expanded.
- Do not put Django models, importable product logic, or app-specific templates
  in `packages/`. Those belong in `apps/web/`.
- Keep packages free of secrets and environment-specific values.
- When changing a token, update `tokens.json`, `tokens.css`, and any consumers
  in the same commit.
- Platform-wide decisions and product docs belong in [`docs/`](../docs/), not
  here.
