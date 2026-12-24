# Caromputer Design Tokens

Shared visual primitives for the Caromputer website and future clients.

## Files

- **`tokens.css`** — live source for the web app. Plain CSS custom properties
  on `:root`, plus `.theme--<brand>` classes that map each sub-brand to an
  accent token.
- **`tokens.json`** — the same values in machine-readable form for future
  Android, iOS, Windows, macOS, and tooling consumers.

There is no generator or build step in this phase. Update both files together
and keep the names aligned (`color.ember` in JSON is `--color-ember` in CSS).

## Token groups

| Group | Examples | Notes |
| --- | --- | --- |
| Color | `ink`, `carbon`, `paper`, `white`, `ember`, `volt`, `circuit`, `sky` | Accent backgrounds pair with `ink` text, not white. |
| Font | `font.display`, `font.body`, `font.mono` | System stacks only; nothing is downloaded. |
| Font size | `xs` through `display` | Display headings use `clamp()`. |
| Space | `1` through `24` | Based on a 4px/8px rhythm. |
| Layout | `pageMax`, `pageGutter`, `borderWidth` | Container width is `min(100% - 2 × gutter, 78rem)`. |
| Radius | `none`, `sm`, `pill` | The visual language is mostly square; pills are reserved for status. |
| Motion | `fast`, `base` | Respect `prefers-reduced-motion` in every client. |

## Brand accents

| Class / brand key | Color token | Used by |
| --- | --- | --- |
| `theme--carender` / `carender` | `sky` | Carender |
| `theme--carazyer` / `carazyer` | `circuit` | Carazyer |
| `theme--carbuilder` / `carbuilder` | `ember` | Carbuilder |
| `theme--inder` / `inder` | `volt` | Inder |
| `theme--gamler` / `gamler` | `ember` | Gamler |
| `theme--harler` / `harler` | `circuit` | Harler |
| `theme--sofer` / `sofer` | `sky` | Sofer |
| `theme--sier` / `sier` | `volt` | Sier |
| `theme--qumer` / `qumer` | `ember` | Qumer |

Components read the accent through `var(--brand)` and should provide an
`ember` fallback when used outside a themed element.

## How the web app loads them

`STATICFILES_DIRS` in `apps/web/caromputer/settings.py` includes this folder.
Templates load `{% static 'tokens.css' %}` before the site stylesheet. In
production WhiteNoise serves a compressed, hashed copy.
