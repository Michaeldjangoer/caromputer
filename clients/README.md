# Caromputer Clients

Minimal, non-runnable client skeletons for the four planned Caromputer
platforms. They exist to make the repository shape clear and to hold one
consistent stack decision; they contain no product logic, screens, or API
calls yet.

| Folder | Platform | Planned stack | Status |
| --- | --- | --- | --- |
| [`android/`](android/README.md) | Android | Flutter (Dart) | Initial skeleton |
| [`ios/`](ios/README.md) | iOS | Flutter (Dart) | Initial skeleton |
| [`windows/`](windows/README.md) | Windows desktop | Flutter (Dart) | Initial skeleton |
| [`macos/`](macos/README.md) | macOS desktop | Flutter (Dart) | Initial skeleton |

## Why Flutter for all four

One framework across mobile and desktop keeps the shared shell, visual
language, offline behavior, and release workflow aligned without maintaining
four separate UI toolchains. Platform-specific native code is still allowed
later where a target genuinely needs it (secure credential storage, file
dialogs, OS integrations), but it is not part of the skeletons.

Each folder currently contains:

- `README.md` — intended stack, API-consumption plan, and scope boundary.
- `pubspec.yaml` — minimal placeholder package metadata.
- `lib/main.dart` — a minimal placeholder entry point.

No generated platform runners (Gradle, Xcode, Visual Studio), dependencies,
assets, or design-token copies are committed. The future Flutter shell will be
scaffolded deliberately after the shared API contract and authentication
approach are agreed.

## How clients will consume the Django API later

- `apps/web/` remains the source of truth for accounts, profiles, and blog
  data and will expose a versioned JSON API over HTTPS.
- Clients will call that API only after the contract, versioning, and auth flow
  are documented in `docs/`.
- Clients will read `packages/design-tokens/tokens.json` rather than copying
  colors and spacing by hand.
- Slow or unstable connections are a first-class case: bundle assets, avoid
  external CDNs at startup, and show clear offline/error states.

## Not in these skeletons

No auth screens, blog screens, profiles, marketplace, 3D viewer, uploads,
comments, likes, notifications, analytics, or API calls. Carender/CDSM stays
in its external repository and is not copied or linked into client code.

## Next step

Define the shared API contract and authentication approach, then scaffold the
first Flutter shell. See [`docs/architecture.md`](../docs/architecture.md) and
[`docs/roadmap.md`](../docs/roadmap.md).
