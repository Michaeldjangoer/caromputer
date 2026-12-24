# Brand Map

Caromputer is the parent platform. It has nine sub-brands: four on the car and
design side, five on the computer side.

> Only Carender is an active external product codebase today; other verticals
> are brand placeholders. Auth + blog are the shared foundation layer.

## Hierarchy

```text
Caromputer
├── Car side
│   ├── Carender
│   ├── Carazyer
│   ├── Carbuilder
│   └── Inder
└── Computer side
    ├── Gamler
    ├── Harler
    ├── Sofer
    ├── Sier
    └── Qumer
```

All nine belong to the same family and share the Caromputer shell, design
language, accounts, and blog. Each keeps its own audience, voice, and future
feature roadmap.

## Sub-brands at a glance

| # | Brand | Side | Discipline | Route | Accent token | Status / future direction |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | **Carender** | Car | Car design & portfolio | `/carender/` | `--color-sky` | Active external product in its own repo; car design, renders, portfolios, future marketplace |
| 02 | **Carazyer** | Car | Car culture & enthusiast community | `/carazyer/` | `--color-circuit` | Brand placeholder; car culture, builds, drives, community |
| 03 | **Carbuilder** | Car | Manufacturers, makers & production | `/carbuilder/` | `--color-ember` | Brand placeholder; companies, makers, production side |
| 04 | **Inder** | Car | Industrial design | `/inder/` | `--color-volt` | Brand placeholder; industrial design, process, portfolios |
| 05 | **Gamler** | Computer | Games & gaming | `/gamler/` | `--color-ember` | Brand placeholder; games, gaming culture, craft |
| 06 | **Harler** | Computer | Hardware | `/harler/` | `--color-circuit` | Brand placeholder; hardware, builds, repairs, silicon |
| 07 | **Sofer** | Computer | Software | `/sofer/` | `--color-sky` | Brand placeholder; software, tools, code, systems |
| 08 | **Sier** | Computer | Superintelligence & advanced AI | `/sier/` | `--color-volt` | Brand placeholder; advanced AI discussion and learning |
| 09 | **Qumer** | Computer | Quantum computing | `/qumer/` | `--color-ember` | Brand placeholder; quantum computing topics |

Accent colors are defined in `packages/design-tokens/tokens.css` and
`tokens.json`. Accent backgrounds are paired with ink text, never white text.

## Brand notes

### Carender

- **Tagline:** Car design, renders, portfolio, and a future marketplace.
- **Audience:** Car designers and the community around car design work.
- **Existing product:** A working Django codebase lives in
  <https://github.com/Michaeldjangoer/cdsm>. The older repository is
  <https://github.com/rookiecoderantony/cdsm>.
- **Boundary:** The working Carender product lives in its own repository for
  now. Nothing from Carender/CDSM has been copied or merged into this
  repository, and Caromputer accounts are not connected to it yet. See
  [`carender.md`](carender.md).

### Carazyer

- **Tagline:** For people who feel the road.
- **Audience:** Drivers, builders, collectors, and trackside regulars.
- **Not yet:** Feeds, car profiles, events, clubs, or messaging.

### Carbuilder

- **Tagline:** Inside the companies that build the machines.
- **Audience:** Makers, engineers, designers, factory-floor storytellers, and
  people who want the human story behind a badge.
- **Not yet:** Company database, spec sheets, reviews, or B2B features.

### Inder

- **Tagline:** Industrial design, from first sketch to final form.
- **Audience:** Independent industrial designers and people who care how
  objects are researched, shaped, and finished.
- **Not yet:** Portfolio uploads, follows, briefs, or hiring tools.

### Gamler

- **Tagline:** Games, play, and the people who make them.
- **Audience:** Players, designers, modders, and critics.
- **Not yet:** Game libraries, reviews database, clans, or match tools.

### Harler

- **Tagline:** The machines under the desk and in your hands.
- **Audience:** PC builders, repairers, hardware enthusiasts, and chip watchers.
- **Not yet:** Build guides database, price tracking, or marketplace listings.

### Sofer

- **Tagline:** Code, tools, and the systems we ship.
- **Audience:** Developers, designers, and technical writers.
- **Not yet:** Code hosting, snippets, job boards, or collaboration tools.

### Sier

- **Tagline:** Advanced AI, discussed with clear eyes.
- **Audience:** Learners, researchers, builders, and people following advanced
  AI and superintelligence.
- **Not yet:** Courses, model leaderboards, or chat tools.

### Qumer

- **Tagline:** Quantum computing, from qubits to the road ahead.
- **Audience:** Curious learners and working researchers.
- **Not yet:** Simulators, course tracks, or research databases.

## Naming and copy rules

- `Caromputer` is one word, capital **C** only.
- `Carender`, `Carazyer`, `Carbuilder`, `Gamler`, `Harler`, `Sofer`, `Sier`,
  and `Qumer` are one word each, capital first letter only.
- `Inder` is one word, capital **I** only.
- Use the sub-brand names as proper nouns, not as generic descriptions
  (`Carazyer`, not "the Carazyer").
- The parent brand is written as `Caromputer`, never `Car Computer` or
  `Caromputer™`.
- English is the source language for all user-facing copy in this phase.
  Write direct, concrete sentences. Avoid hype, fake urgency, and claims about
  features that do not exist.
- A placeholder must say that it is a placeholder. Do not describe planned
  features in the present tense.
- Carender is the exception in status, not in scope: its page must say clearly
  that the working product lives in its own repository for now.

## Where brand data lives

The placeholder copy is in `apps/web/pages/brands.py` as a static tuple. It is
presentation data for the stub, not a domain model. When a sub-brand gets real
features, move its data into the service that owns it and keep this file only
as the directory/navigation source or replace it with an API-backed directory.
