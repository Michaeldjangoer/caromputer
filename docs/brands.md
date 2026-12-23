# Brand Map

TechLovers is the parent platform. The four sub-brands below are established as
names, directions, and placeholder routes only. None of them has product logic
in this repository yet.

## Hierarchy

```text
TechLovers
├── Manufacturers
├── IndeSome
├── AutoLovers
└── Carender
```

All four belong to the same family and will share the TechLovers foundation
where it makes sense (identity, design language, navigation, and later shared
platform services). Each keeps its own audience, voice, and feature roadmap.

## Sub-brands at a glance

| # | Brand | Discipline | Placeholder route | Accent token | Future direction |
| --- | --- | --- | --- | --- | --- |
| 01 | **Manufacturers** | Industry & engineering | `/manufacturers/` | `--color-ember` | Company profiles, model histories, engineering stories, and how things are made |
| 02 | **IndeSome** | Industrial design | `/indesome/` | `--color-volt` | Independent industrial design portfolios, process work, and critique |
| 03 | **AutoLovers** | Car culture | `/autolovers/` | `--color-circuit` | Ownership stories, build logs, technical talk, meets, and local communities |
| 04 | **Carender** | Car design & portfolio | `/carender/` | `--color-sky` | Car design community, portfolios, and a future marketplace — existing app stays separate for now |

Accent colors are defined in `packages/design-tokens/tokens.css` and
`tokens.json`. Accent backgrounds are paired with ink text, never white text.

## Brand notes

### Manufacturers

- **Tagline:** Inside the companies that build the machines.
- **Audience:** Makers, engineers, designers, factory-floor storytellers, and
  people who want the human story behind a badge.
- **Not yet:** Company database, spec sheets, reviews, or B2B features.

### IndeSome

- **Tagline:** Industrial design, from first sketch to final form.
- **Audience:** Independent industrial designers and people who care how
  objects are researched, shaped, and finished.
- **Not yet:** Portfolio uploads, follows, briefs, or hiring tools.

### AutoLovers

- **Tagline:** For people who feel the road.
- **Audience:** Drivers, builders, collectors, and trackside regulars.
- **Not yet:** Feeds, car profiles, events, clubs, or messaging.

### Carender

- **Tagline:** Car design, portfolios, and a future marketplace.
- **Audience:** Car designers and the community around car design work.
- **Existing product:** A working Django codebase lives in
  <https://github.com/Michaeldjangoer/cdsm>. The older repository is
  <https://github.com/rookiecoderantony/cdsm>.
- **Not yet:** Any copied or merged Carender feature. See
  [`carender.md`](carender.md).

## Naming and copy rules

- `TechLovers` is one word, capital **T** and capital **L**.
- `IndeSome` keeps the capital **S** in the middle.
- `AutoLovers` is one word, capital **A** and capital **L**.
- Use the sub-brand names as proper nouns, not as generic descriptions
  (`AutoLovers`, not "the Auto Lovers").
- The parent brand is written as `TechLovers`, never `Tech Lovers` or
  `TechLovers™`.
- English is the source language for all user-facing copy in this phase.
  Write direct, concrete sentences. Avoid hype, fake urgency, and claims about
  features that do not exist.
- A placeholder must say that it is a placeholder. Do not describe planned
  features in the present tense.

## Where brand data lives

The placeholder copy is in `apps/web/pages/brands.py` as a static tuple. It is
presentation data for the stub, not a domain model. When a sub-brand gets real
features, move its data into the service that owns it and keep this file only
as the directory/navigation source or replace it with an API-backed directory.
