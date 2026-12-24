# macOS Client (Placeholder)

This folder is reserved for a future Caromputer macOS app. There is no client
code here yet.

## What must exist before scaffolding

- A clear desktop use case that the web app does not already serve well.
- A stable API contract and native authentication approach.
- A decision on native Swift/SwiftUI versus another client strategy.
- A plan for consuming `packages/design-tokens/tokens.json`.

## Non-negotiables for the future client

- Works on slow or unstable connections and degrades clearly offline.
- Bundles fonts and icons instead of fetching them at startup.
- Uses the shared Caromputer tokens and English-first copy.
- Does not copy Carender code or data models into the client.
