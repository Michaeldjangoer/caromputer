# Caromputer iOS Client

**Status: initial skeleton only.** There is no runnable iOS app, product
screen, or API call in this folder yet.

## Intended future stack

- **Flutter (Dart)** targeting iOS. Caromputer plans to use Flutter for all
  four client targets (Android, iOS, Windows, macOS) so the shared shell,
  design language, and offline behavior stay consistent.
- Platform-specific Swift code only when iOS needs it (for example Keychain
  storage or a future native integration). An Xcode workspace and signing
  configuration are intentionally not committed yet.
- The exact iOS deployment target, bundle identifier, and Flutter version will
  be fixed when the real Flutter shell is scaffolded on a Mac.

This folder currently contains only:

- `pubspec.yaml` — minimal placeholder package metadata; there are no app
  dependencies beyond Flutter itself.
- `lib/main.dart` — a minimal placeholder entry point with no product logic.

## How it will consume the Caromputer Django API later

- The Caromputer Django web app in `apps/web/` will own accounts, profiles, and
  blog data and expose a versioned JSON API over HTTPS.
- The iOS client will call that API later; the API contract, versioning, and
  authentication flow (token or session-based) still need a written decision
  before client code is added, including App Store requirements.
- The client will read design values from `packages/design-tokens/tokens.json`
  so colors, type, spacing, and sub-brand accents stay aligned with the web
  app.
- Network access must degrade gracefully on slow or unstable connections, with
  clear offline and error states and no external CDN dependency at startup.

## Not in this skeleton

No auth screens, blog screens, profiles, marketplace, 3D viewer, uploads,
comments, likes, analytics, or API calls. No Carender/CDSM code or data models
are copied here.

## Next step

Write the shared API contract and authentication approach, then scaffold the
first Flutter shell in this folder on a Mac. See
[`clients/README.md`](../README.md) and
[`docs/architecture.md`](../../docs/architecture.md).
