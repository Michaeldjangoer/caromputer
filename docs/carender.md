# Carender and Caromputer

## Current relationship

Carender is the car-design sub-brand in the Caromputer family. It already has a
working Django application in separate repositories:

- **Main / newer repository:** <https://github.com/Michaeldjangoer/cdsm>
- **Older repository:** <https://github.com/rookiecoderantony/cdsm>
- **Live demos (information only; cold starts can take roughly 30 seconds):**
  <https://cdsm.onrender.com> and <https://cdsm-2.onrender.com>

In this repository, Carender is currently:

- one entry in the static brand directory;
- one placeholder route at `/carender/`;
- a link from that page to the existing main repository;
- this document.

> Only Carender is an active external product codebase today; other verticals
> are brand placeholders. Auth + blog are the shared foundation layer.

Caromputer's new accounts and blog are **not** connected to Carender. A person
who registers on Caromputer does not get a Carender session, and Carender users
do not automatically get Caromputer accounts.

## What was intentionally not done

- No Carender/CDSM source code, templates, models, migrations, settings, static
  assets, or dependencies were copied into this repository.
- No shared database, shared session, reverse proxy, SSO flow, or API bridge was
  added.
- No Carender feature was reimplemented behind the `/carender/` placeholder.
- No claim is made that `/carender/` is the Carender application. It is a
  placeholder in the Caromputer foundation that clearly points to the working
  product's own repository.

## Why the boundary exists

Merging a working Django app into a new foundation before deciding ownership
would create avoidable risk:

- **Two sources of truth.** Models, auth users, and migrations could drift or
  collide.
- **Unclear auth ownership.** Caromputer now has its own `auth.User` accounts.
  It is not yet decided whether Carender's user table, Caromputer identity, or
  an external provider is the long-term source of truth.
- **Coupling without a contract.** UI copies can be merged, but data ownership
  and URLs must be decided first.
- **Deployment unknowns.** The existing app may have its own database, media
  storage, settings, and Render service; merging late is easier than untangling
  an accidental merge.

## Integration options

These are options for a future decision. None is implemented.

| Option | Shape | Pros | Costs / risks |
| --- | --- | --- | --- |
| **A. Link out / subdomain handoff** | Keep Carender deployed separately; point Caromputer navigation to it (for example `carender.caromputer.com`). | Fastest, lowest risk, independent deploys. | Two visual identities and possibly two sign-ins; shared navigation is only cosmetic. |
| **B. Shared identity (SSO/OIDC)** | Each app keeps its own data and deploy, but Caromputer identity is the account source of truth; Carender accepts it. | One login, clear ownership, independent scaling. | Requires an identity provider or carefully designed OAuth/OIDC bridge, redirect handling, and user migration/linking. |
| **C. API-backed integration** | Caromputer or a shared service calls Carender APIs for portfolio/design data; UI stays in each app. | Keeps domains separate while allowing combined experiences. | Needs stable APIs, auth between services, rate limiting, and error handling. |
| **D. Merge codebases** | Move Carender's Django app into this monorepo. | One codebase and one deploy in theory. | Highest immediate risk: migrations, auth models, templates, dependencies, media, and deployment all collide. Not recommended without a strong reason. |

### Working preference

Keep Carender independent during the foundation. If the next decision is to
integrate, start with **Option A** for navigation and a written mapping of
Carender's auth/user model, then evaluate **Option B** for shared sign-in. Do
not start with Option D.

## Questions the decision must answer

1. **Identity:** Which system owns a person's account and password? Does
   Carender already have users that must keep their credentials? How do
   Caromputer's new accounts relate to them?
2. **URLs:** Should Carender eventually live at `/carender/` on the main
   domain, at `carender.caromputer.com`, or stay on its current host?
3. **Data:** Which data belongs to Carender, which belongs to the shared
   platform, and which (if any) is duplicated?
4. **Auth flow:** If shared sign-in is chosen, is OIDC via a provider the right
   fit, or is a same-domain session bridge acceptable for the web app?
5. **Deployment:** Does Carender keep its own Render service and database? What
   are its environment variables, media storage, and cold-start behaviour?
6. **Marketplace:** Is the marketplace part of Carender only, or a shared
   Caromputer capability? This affects payments, listings, and moderation.
7. **Visual system:** Will Carender adopt Caromputer tokens gradually, or keep
   its current design until a redesign is scoped?

## Decision output

Record the outcome as a short ADR (Architecture Decision Record), for example
`docs/decisions/0001-identity-and-carender-boundary.md`, covering:

- the chosen option and why;
- what stays in the Carender repository;
- what, if anything, moves into this repository;
- auth and URL ownership;
- migration steps for existing users and data;
- rollout and rollback plan.

Until that record exists, the placeholder route remains the only Carender code
in this repository.
