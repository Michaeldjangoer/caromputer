# Decision Records

Short Architecture Decision Records (ADRs) for choices that affect more than
one app or sub-brand.

## Naming

Use `NNNN-short-title.md`, for example:

`0001-identity-and-carender-boundary.md`

## Suggested shape

- **Status:** proposed, accepted, superseded, or rejected
- **Date**
- **Context:** what problem or constraint triggered the decision
- **Options considered:** brief list with trade-offs
- **Decision:** what was chosen
- **Consequences:** what becomes easier or harder
- **Follow-up work:** links to slices, issues, or migration steps

## Open decisions

- **ADR-001 — Shared auth with Carender or first real content.** See
  [`../carender.md`](../carender.md) and [`../roadmap.md`](../roadmap.md).
  Caromputer now has its own accounts and blog; the next decision is whether to
  connect identity with Carender or focus on real content first.
