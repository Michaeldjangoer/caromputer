# Roadmap and Near-Term Scope

## Status

**Caromputer foundation ready.** The repository contains:

- the Caromputer rebrand with nine sub-brand placeholder routes;
- Django auth (register, login, POST-only logout);
- public profiles with owner editing;
- a per-user Markdown blog with public list, detail, and author archive;
- shared design tokens, tests, documentation, and a Render Blueprint with
  PostgreSQL.

> Only Carender is an active external product codebase today; other verticals
> are brand placeholders. Auth + blog are the shared foundation layer.

Deliberately absent: comments, likes, follows, notifications, uploads,
marketplace, payments, courses, 3D viewer, and mobile/desktop client code.

## Next: Decision gate (no feature code yet)

Before adding Carender integration or a larger content surface, write a short
decision record for **shared auth with Carender or first real content**. The
full Carender question list is in [`carender.md`](carender.md).

The decision should choose one primary path:

1. **Shared auth decision with Carender (recommended if Carender is the next
   priority).** Start with an ADR that maps Carender's user model, deployment,
   and URL strategy. Choose link-out, shared sign-in (SSO/OIDC), or API
   integration. Do not begin by merging the codebase.
2. **First real content (recommended if community growth is the next
   priority).** Keep Carender separate and linked. Seed the Caromputer blog and
   brand pages with real editorial work, written by real accounts, to prove the
   shared foundation in use.
3. **Something smaller.** Improve copy, accessibility, or performance only,
   with no new product surface. This is valid if priorities changed, but it
   should be an explicit choice.

Record the result in `docs/decisions/` before implementation begins.

## Completed slice: Shared foundation (auth + profiles + blog)

This slice is implemented and tested. It includes:

- Django's built-in `User` plus `accounts.Profile` (display name, short bio,
  optional website/social links, join date).
- Register, login, and POST-only logout with CSRF protection.
- Public profile at `/u/<username>/`, self redirect at `/profile/`, and owner
  editing at `/profile/edit/`.
- `blog.Post` with title, Markdown body, `published_at`, and unique slug.
- Owner-only create/edit/delete at `/blog/new/`, `/blog/<slug>/edit/`, and
  `/blog/<slug>/delete/`.
- Public post list at `/blog/`, post detail at `/blog/<slug>/`, and per-author
  archive at `/blog/authors/<username>/`.
- Server-side Markdown rendering and `nh3` sanitization; no client-side
  Markdown library or CDN.
- Future-dated posts hidden from public lists/detail until `published_at`,
  with author preview and a "Scheduled" marker in the author archive.
- SQLite locally and PostgreSQL through `DATABASE_URL` on Render.

### Explicitly out of scope for this slice

- Comments, likes, reactions, follows, mentions, or notifications.
- Image/video uploads, avatars, or media storage.
- Password reset email delivery, email verification, and social login.
- Marketplace, listings, payments, orders, or commissions.
- Carender data migration or SSO.
- Native client code.

## Later slices (not scoped yet)

These are placeholders for planning, not commitments:

- **Carender integration:** link-out, shared sign-in, and/or API-backed
  portfolio discovery once the decision record exists.
- **First real content:** editorial posts, brand page copy, and a small set of
  seed accounts/posts for launch.
- **One sub-brand community:** a narrow vertical for one brand (for example
  Harler build logs or Carazyer road notes) built on the shared identity layer.
- **Cross-platform clients:** initial Flutter skeletons exist under `clients/`
  for Android, iOS, Windows, and macOS. Real shells and API calls wait for the
  shared API contract and auth model.
- **Localization:** Persian and other languages after English content
  stabilizes.

## Near-term rules

- One vertical slice at a time, with a clear definition of done.
- Do not build shared abstractions before two real consumers need them.
- Keep the web app deployable on Render after every merge.
- Keep the no-CDN, low-bandwidth rule in every slice.
- Keep Carender in its own repository until an ADR says otherwise.
