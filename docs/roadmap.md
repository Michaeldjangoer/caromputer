# Roadmap and Near-Term Scope

## Status

**Foundation complete.** The repository contains the monorepo skeleton, the
Django web stub with a landing page and four sub-brand placeholder routes,
shared design tokens, tests, documentation, and a Render Blueprint.

There is no authentication, database schema, feed, marketplace, or mobile
client code yet.

## Next: Decision gate (no feature code)

Before adding accounts or Carender integration, write a short decision record
for **identity and the Carender boundary**. The full question list is in
[`carender.md`](carender.md).

The decision should choose one primary path:

1. **Shared identity first (recommended default).** Build TechLovers accounts
   and a minimal profile shell on the new foundation. Carender remains separate
   and linked. This unlocks every later social feature on a clean base.
2. **Carender integration first.** Start by documenting Carender's auth model
   and deployment, then choose link-out, shared sign-in, or API integration.
   Do not begin by merging the codebase.
3. **Something smaller.** Keep the foundation static and improve copy or
   accessibility only, with no auth work. This is valid if priorities changed,
   but it should be an explicit choice.

Record the result in `docs/decisions/` before implementation begins.

## Recommended first vertical slice: Identity and profile shell

Assuming the shared-identity path is chosen, the first vertical slice should be
deliberately narrow.

### In scope

- One new Django app under `apps/web/` (for example `accounts`) with a custom
  user model or an explicitly documented auth approach.
- Sign up, log in, and log out with server-rendered forms.
- A minimal profile page with:
  - display name;
  - one primary brand interest chosen from the four sub-brands;
  - optional short bio, only if it does not expand the slice;
  - no avatar uploads.
- Session-aware navigation on the landing and brand pages: show sign-in links
  when signed out and the member's display name plus log-out when signed in.
- Database configuration suitable for local development and Render PostgreSQL.
- Tests for form validation, access control, redirects, and the profile page.
- No JavaScript requirement; forms work with plain HTML and CSS.

### Out of scope

- Feeds, posts, comments, reactions, follows, mentions, or notifications.
- Password reset email delivery, email verification, and social login.
- Profile pictures, media storage, or rich text editing.
- Marketplace, listings, payments, orders, or commissions.
- Carender data migration or SSO.
- Native client code.

### Acceptance criteria

- A new visitor can create an account, log in, edit their display name and
  primary brand interest, log out, and log back in.
- Profile pages are private by default, or the visibility rule is explicitly
  documented and tested.
- All new pages reuse the shared tokens and page shell without adding external
  requests.
- `python manage.py check` and `python manage.py test` pass, and the deployment
  blueprint works with the new database.
- The Carender boundary is unchanged unless a separate decision says otherwise.

### If Carender integration is chosen first instead

The equivalent first slice is an integration spike, not a merge:

- deploy or inspect Carender as its own service;
- document its auth/user model, data model, and environment;
- decide URL strategy and identity ownership in an ADR;
- implement at most a link-out from the TechLovers `/carender/` placeholder;
- copy no Carender code into this repository until the ADR is accepted.

## Later slices (not scoped yet)

These are placeholders for planning, not commitments:

- **Community core:** one sub-brand community with posts and comments, built
  on the identity slice.
- **Brand content:** directory entries and editorial pages for Manufacturers
  and IndeSome.
- **Car culture tools:** build logs or event listings for AutoLovers.
- **Carender integration:** shared sign-in and/or API-backed portfolio
  discovery once the decision record exists.
- **Native clients:** Android, iOS, and macOS apps after the API and auth model
  are stable.
- **Localization:** Persian and other languages after English content stabilizes.

## Near-term rules

- One vertical slice at a time, with a clear definition of done.
- Do not build shared abstractions before two real consumers need them.
- Keep the web app deployable on Render after every merge.
- Keep the no-CDN, low-bandwidth rule in every slice.
