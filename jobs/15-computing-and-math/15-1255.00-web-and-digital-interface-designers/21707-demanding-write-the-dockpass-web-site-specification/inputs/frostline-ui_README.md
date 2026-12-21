# Frostline UI

Stony Island Cold Storage design system. Maintained by Digital (alice.vandenberg@stonyislandcold.com).

Current release: **4.2.0** (9 June 2026)

## What it is

React components and design tokens for company web sites. Styling is Tailwind CSS utility classes compiled by the Vite plugin. Components ship as ES modules. We do not ship polyfills or a legacy build.

```json
{
  "name": "@sics/frostline-ui",
  "version": "4.2.0",
  "type": "module",
  "peerDependencies": { "react": "^19.1.0", "react-dom": "^19.1.0" },
  "dependencies": {
    "tailwindcss": "^4.1.8",
    "@tailwindcss/vite": "^4.1.8",
    "i18next": "^25.2.0"
  },
  "devDependencies": { "typescript": "~5.8.3", "vite": "^7.0.0" }
}
```

## Breakpoints (CSS px, min-width)

| Name | Width | Layout |
|---|---|---|
| base | 0 | One column, sticky header |
| md | 768 | Two columns |
| lg | 1024 | Two columns, side navigation |
| xl | 1280 | Max content width 1200 |

## Tokens

| Token | Value | Use |
|---|---|---|
| `--ink` | `#14252F` | Text |
| `--paper` | `#FFFFFF` | Background |
| `--frost` | `#E4EEF3` | Panels |
| `--lake` | `#0B5C7D` | Primary buttons, links |
| `--signal` | `#F2A900` | Called / attention. Never with white text. |
| `--stop` | `#B3261E` | Errors |
| `--ok` | `#1E7A46` | Done |
| Type | Public Sans 400, 600, 800 | Base 16 px, line height 1.5 |
| Space | 4 px steps | |
| Radius | 6 px | |

## Components

| Component | Notes |
|---|---|
| `SiteHeader` | Logo left; language menu and Help right. Fixed to the top of the viewport, 72 px high. No other position. |
| `Button` | 44 px high (`md`), 56 px (`lg`). Primary, secondary, danger. |
| `TextField`, `SelectField`, `DateField` | Label above, hint below label, error below field. 44 px high. |
| `NumberPad` | 3 x 4 keys, 72 px keys, 8 px gaps. |
| `ScreenKeyboard` | Full width of container, 5 rows, 288 px high. Opens directly below the active field. |
| `StatusBadge` | Colour plus word. Never colour alone. |
| `DataTable` | Sorts, pages at 25 rows, collapses to cards below `md`. |
| `Toast`, `Dialog` | Dialog traps focus. |

## Changes

- **4.2.0** NumberPad added for DockPass.
- **4.0.0** Moved from Tailwind 3 to Tailwind 4 and from React 18 to 19. 3.x is archived and gets no fixes.
