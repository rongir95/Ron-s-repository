# DAZN (Non-TV) Core Components: design system reference

Source: Figma file `cCm774ERYb9fOILrILWaGK` ("(Non-TV) Core Components"), read-only extraction on 2026-11-29.
Target: an HTML prototype on a **375 x 812 phone** (dark theme). Mobile specs come first. Tablet, desktop and TV are mentioned only briefly.

Conventions used below
- `{token/name}` is the Figma variable bound to a value. Hex values are what the variable resolves to in the **dark** (default) mode.
- `#rrggbbaa` and `@NN%` both mean colour with alpha.
- Figma letter-spacing tokens are in **percent of font size**. "ls 1" means `letter-spacing: 0.01em` (0.12px at 12px, 0.14px at 14px).
- `lh 100` means `line-height: 1` (Figma "100%"). Body styles use ratios such as 1.5.
- Node ids are written as `1234:5678`. Open one in Figma with `?node-id=1234-5678`.

Font: **DAZN Oscine** everywhere (`font/primary-font`, older alias `font/family`). The file uses only two weights, Regular (400) and Bold (700). Fallback stack: `"DAZN Oscine", "Helvetica Neue", Arial, sans-serif`.

---

## 1. Tokens

### 1.1 Colour: surfaces (dark theme)

| Token | Hex | Use |
|---|---|---|
| `surface/default-0` | `#080e12` | App background, page, header when solid, bottom nav, text field background |
| `surface/container-1` | `#0c161c` | Cards, dialog body, dropdown, segmented track, quick-link chips, consent card |
| `surface/container-2` | `#1b2326` | Bottom sheet background and sheet footer. Also used as primary button disabled surface |
| `surface/container-3` | `#242d33` | Toast, default rounded tab, payment message, selected segment |
| `surface/container-4` | `#3d4549` | Toggle "off" track, age label background |
| `surface/inverse` | `#f9fafa` | Toggle knob, inverted (white) surfaces |
| `fill/overlay-1` | `#f9fafa0a` | Very subtle overlay (dialog close button) |
| `fill/overlay-3` | `#f9fafa1f` | Media-label pill, menu item hover |
| `fill/overlay-4` | `#f9fafa29` | Selected segment in segmented control |
| `semantic/base/surface/transparent/soft` | `#ffffff1a` | Disabled field, pill tab default |
| `semantic/base/surface/transparent/default-bg [btns]` | `#ffffff33` | Icon buttons on imagery (tile bell, sheet close), selected pill tab |
| `fill/scrim` = `semantic/base/surface/backdrop` | `#080e12a3` (64%) | Scrim behind dialogs and sheets. Also the background of floating icon buttons |
| `semantic/base/surface/full-color/bold` | `#ced0d2` | Sheet handle |

### 1.2 Colour: text and icons

| Token | Hex | Use |
|---|---|---|
| `text/primary` (`semantic/base/text/default`) | `#f9fafa` | Main text and icons |
| `text/secondary` | `#c5c7ca` | Secondary copy, tile meta, toast description, unselected tab label |
| `semantic/base/text/subtle` | `#b3b9bb` | Small meta icons (MTA chips) |
| `text/tertiary` | `#8d9295` | Placeholder, inactive bottom-nav item, divider "or" |
| `text/disabled` | `#4d5457` | Disabled button text |
| `text/inverse` | `#080e12` | Text on white or yellow surfaces |
| `semantic/state/text/brand` | `#fffa00` | Brand-yellow text and accents |

### 1.3 Colour: borders

| Token | Hex | Use |
|---|---|---|
| `border/full-color/default` | `#3d4549` | Dividers, cards, unselected underline tab, disabled field |
| `border/full-color/subtle` | `#242d33` (older lib `#202327`) | Header bottom border when scrolled, bottom-nav top border, dropdown border |
| `border/full-color/strong` = `semantic/base/border/full-color/subtle` | `#6d7377` | Text field border (idle) |
| `semantic/base/border/full-color/bold` | `#ced0d2` | Text field border (focused) |
| `semantic/base/border/full-color/max` | `#f9fafa` | Max-contrast border |
| `border/transparent/subtle` | `#f9fafa1a` | Dialog outline |
| `border/transparent/default` | `#f9fafa33` | Navigation icon-button ring, avatar progress track |
| `semantic/state/border/brand` | `#fffa00` | Selected underline tab, focus |
| `semantic/state/border/critical` | `#ff8d8d` | Error field border, payment error |
| Border widths | `border/default` 1px, `border/strong` 2px | |

### 1.4 Colour: brand and accents

| Token | Hex | Notes |
|---|---|---|
| `brand/primary` | `#f7ff1a` | DAZN yellow. "Present/Today" label, "New" feature label, brand divider |
| `brand/secondary-100` | `#fbed7d` | Gold gradient light stop |
| `brand/secondary-200` | `#f2af3d` | Gold gradient dark stop |
| `subscribe-gold` (gradient) | `linear-gradient(90deg,#fbed7d,#f2af3d)` | Subscribe button, PPV label, "Most popular" badge, gold divider, FanZone logo. Some nodes run the gradient the other way, `#f2af3d` to `#fbed7d` |
| `gold/gold-700` | `#cfa120` | Premium subscription card details |
| `accent/live-100` | `#d12424` | LIVE label, live progress bar, danger/live buttons, notification dot (`semantic/state/surface/default`) |
| `accent/error-100` / `-200` | `#fd948e` / `#460209` | Error text / error label background |
| `accent/success-100` / `-200` | `#6edb98` / `#02321f` | Toggle on, savings text / gift and bandwidth label background |
| `accent/warning-100` | `#ffae36` | Warnings, avatar warning badge |
| Watch Party lavender | `#949EFF` | Appears in field variables (watch party feature) |
| AI gradient | `#8923a0` to `#f1a322` to `#fffa00` | "Beta ai" feature label outline |

Light theme: the variables have a light mode. **Plan** (`1918:6704`) and the new **Tooltip** (`15466:8514`) are drawn in light mode: surface `#ffffff`, container-1 `#f9fafa`, text/primary `#080e12`, text/secondary `#3d4549`, border subtle `#ced0d2`, `semantic/text/state/interactive` `#006fe8`, `semantic/state/text/success` `#147e4a`, text/disabled `#9ea2a4`.

Legacy library drift: some older components still bind to `components/button/...` variables with slightly different values: primary surface `#f8f8f8`, text `#0c1216`, secondary surface `#c3d1db1a`, `text/primary #f8f8f8`, `text/secondary #ced0d2`, `text/tertiary #858b93`, `surface/default #060606`. Use the current values (`#f9fafa`, `#080e12`, `#f9fafa1a`).

### 1.5 Typography (DAZN Oscine)

| Style token | Size / line-height | Weight | Letter-spacing | Use |
|---|---|---|---|---|
| `display/d1` (48/52/56/72) | 48 / 1.2 | Bold | 0 | Display. Values in brackets are mobile/tablet/desktop/TV sizes |
| `heading/h2` (28/32/32/40) | 28 / 1.32 | Bold | 0 | Large headings |
| `heading/md-bold` | 20 / 1.32 | Bold | 0 | Rail header, plan title |
| `Heading/h5` (20/22/24) | 20 / 1.32 | Regular | 0 | Dialog title |
| `heading/sm-bold` | 18 / 1.38 | Bold | 0 | Sheet titles, subscription card titles |
| `Body/long paragraph` | 16 / 1.55 | Regular | 0 | Dialog body |
| `Body/short paragraph`, `trimmed/md-regular` | 16 / 1.0 | Regular | 0 | Text field input and placeholder |
| Title 16 Bold (tile title, quick link, list item, sub-page title) | 16 / auto (about 21px) | Bold | 0 | |
| `caption/sm-regular` | 14 / 1.5 | Regular | 0 | Toast description, tooltip body, card copy |
| `caption/sm-bold` | 14 / 1.5 | Bold | 0 | Tooltip title |
| `caption/xs-regular` | 12 / 1.52 | Regular | 0 | Consent copy, legal text |
| `caption/xs-bold` | 12 / 1.52 | Bold | 0 | List titles |
| `button/lg` | 16 / 1.0 | Bold | 0 | Large button |
| `button/md` | 14 / 1.0 | Bold | 1% | Medium button, tabs, segmented selected, menu item |
| `button/sm` | 12 / 1.0 | Bold | 1% | Small button |
| `label/sm UPPERCASE` | 14 / 1.0 | Bold | 1% | Large labels (desktop) |
| `label/xs` and `label/xs UPPERCASE` | 12 / 1.0 | Bold | 1% | Tile labels (LIVE, PPV...), media labels, MTA chips, tile meta |
| `trimmed/xs-regular` | 12 / 1.0 | Regular | 1% | Floating label in text field |
| Bottom nav label | 12 / auto | Regular | 1% | |

### 1.6 Spacing, sizing, radius, elevation

- Spacing scale (`spacing/*`): `0, 2, 4 (6xs), 6, 8, 10 (3xs), 12, 16, 20, 24`. Aliases: `spacer/spacer-2xs 4`, `-xxs 6`, `-sm 12`, `-md 16`, `-md-lg 20`, `-lg 24`, `spacing/md-plus 24`.
- Page gutters: `side-margin/base` = `device-padding/default` = **16px**. Mobile grid width 375 (`grid/width`), viewport 375 x 812.
- Inline sizing (`sizing/inline/*`): `min 4, xxs 12, xs 16, sm 20, md 24, lg 32, xl 40, xxl 48, 3xl 56`. Icons are usually 24 (md), 20 in small buttons, 16 in tile/sheet utility buttons.
- Radius (`radius/*`): `none 0, 2, 4, 6, 8, 10 (round-corners/radius-md), 12, 18 (radius-xxl), full 9999`.
  - 2: labels. 6: segments. 8: buttons, inputs, toasts, tabs, quick-link chips. 9-10: segmented track, dropdown, tiles. 12: bottom sheet top, cards, consent. 18: mobile dialog. Full: pills, icon buttons, avatars, toggles.
- Elevation:
  - `below/elevation-10`: `0 2px 4px #11182714`
  - `shadow-lg`: `0 4px 8px #080e1229` (dropdown)
  - Toggle knob: `0 3px 1px #0000000f, 0 3px 8px #00000026`

### 1.7 Suggested CSS variables

```css
:root{
  --font: "DAZN Oscine","Helvetica Neue",Arial,sans-serif;
  --surface-0:#080e12; --container-1:#0c161c; --container-2:#1b2326; --container-3:#242d33; --container-4:#3d4549;
  --inverse:#f9fafa; --overlay-1:#f9fafa0a; --overlay-3:#f9fafa1f; --overlay-4:#f9fafa29;
  --soft:#ffffff1a; --btn-glass:#ffffff33; --scrim:#080e12a3;
  --text-1:#f9fafa; --text-2:#c5c7ca; --text-3:#8d9295; --text-dis:#4d5457; --text-inv:#080e12; --text-subtle:#b3b9bb;
  --border-default:#3d4549; --border-subtle:#242d33; --border-strong:#6d7377; --border-bold:#ced0d2;
  --border-t-subtle:#f9fafa1a; --border-t-default:#f9fafa33; --border-brand:#fffa00; --border-critical:#ff8d8d;
  --brand:#f7ff1a; --brand-yellow:#fffa00; --gold-1:#fbed7d; --gold-2:#f2af3d; --gold:linear-gradient(90deg,#fbed7d,#f2af3d);
  --live:#d12424; --error:#fd948e; --error-bg:#460209; --success:#6edb98; --success-bg:#02321f; --warning:#ffae36;
  --r-2:2px; --r-6:6px; --r-8:8px; --r-10:10px; --r-12:12px; --r-18:18px; --r-full:9999px;
  --gutter:16px;
}
body{background:var(--surface-0);color:var(--text-1);font-family:var(--font);}
```

---

## 2. Components

The newest component families have names like `button/cta`, `Tabs/Rounded-corners` and `Labels/Across_all_devices`, and most carry 2026 changelogs. Legacy families have dot-prefixed per-device names (`.mobile/...`, `.tv/...`). Where both exist, use the new one.

### 2.1 Buttons (page `Buttons` 2:33)

**button/cta**, component set `14637:30215` (new, use this).
Figma description: "Primary call-to-action button. Set Type for emphasis, State for interaction, Size (lg/md/sm), and Device. Turn on 'Icon only' for an icon-only CTA, and use the Leading/Trailing icon slots to add icons. Colours resolve per theme from the Colors mode."
- Properties: Device `Mobile.Tablet` | `Desktop`; Type `Primary | Secondary | Tertiary | Danger | Subscribe | Live`; State `Default | Pressed | Disabled` (Subscribe and Live: Default only); Size `lg | md | sm`; Icon only `Yes/No`; booleans for leading and trailing icon plus instance-swap slots.
- Mobile sizes, hug width, `display:inline-flex; align-items:center; justify-content:center; border-radius:8px`:

| Size | Height | Padding | Gap | Icon | Text |
|---|---|---|---|---|---|
| lg (`14637:30216`) | 48 | 12 | 8 | 24 | `button/lg` 16 Bold, ls 0 |
| md (`14637:30274`) | 40 | 8 | 8 | 24 | `button/md` 14 Bold, ls 1% |
| sm (`14637:30332`) | 32 | 6 vertical, 8 horizontal | 6 | 20 | `button/sm` 12 Bold, ls 1% |
| Icon only | 48 / 40 / 32 square | | | | |

(Desktop: lg 48, md 40, sm 36.)

- Colours (`component/button/*`):

| Type | Default surface / text | Pressed (tap) | Disabled |
|---|---|---|---|
| Primary | `#f9fafa` / `#080e12` | `#b5b9bb` / `#080e12` | `#1b2326` / `#4d5457` |
| Secondary | `#f9fafa1a` / `#f9fafa`, 1px border transparent (`#f9fafa00`) | `#f9fafa33` | `#f9fafa14` / `#4d5457` |
| Tertiary | transparent / `#f9fafa` | `#f9fafa1a` | transparent / `#4d5457` |
| Danger (`error`) | `#d12424` / `#f9fafa` | | |
| Live | `#d12424` / `#f9fafa` | | |
| Subscribe | gold gradient `#fbed7d` to `#f2af3d` / `#080e12` | | |

- Changelog: 01.07.26, in the light theme the secondary button got a stroke.
- HTML/CSS: `<button class="btn btn--primary btn--lg">`. Use `min-width: 0` and hug content. For full-width CTAs use `width:100%` (343px on a 375 screen with 16px gutters). Pressed state goes on `:active`.

**button/group-buttons** `14637:32961`. Description: "Container that arranges multiple buttons together." Width 343, gap 12.
- `(1) full width`: one primary.
- `(2) Vertically`: primary above secondary, both full width.
- `(2) Horizontally 1`: two equal buttons (`flex:1`).
- `(2) Horizontally 2` and `(3) Horizontally` are marked **"Use it only for Tablet and Desktop"**.
- Changelog 22.06.26: layout updated.

**IconButton / non-CTA** `14637:32918`. Circle (`radius full`) with padding 8.
- Sizes: sm 32 (icon 24 inside) and xs 24.
- `With fill?=True`: background `fill/scrim #080e12a3`, icon `#f9fafa`. False: transparent.

**IconButton / navigation** `14637:32927`. 32 circle, background `#080e12a3`, 1px inside border `#f9fafa33`, 16px chevron. Back/Forward x Enabled/Pressed/Disabled.

**across-platform/icon-button** `438:7265` (older). lg 48 / sm 32 / xs 24, corner default or rounded, fill true/false, states default/hover/focus/disabled. On imagery it appears as a 32 circle with `#ffffff33` background (tile bell, sheet close 24).

**button/social (Follow)** `14643:40869`
- Pill, height 32, padding 0 12, gap 6, Bold 14.
- `Follow`: primary colours (`#f9fafa` background, `#080e12` text).
- `Following`: secondary colours (`#f9fafa1a`, `#f9fafa`).
- Icon type: 32 circle.
- Changelog 04.08.26: the leading icon was dropped.

**Toggle** `button/toggle` `14644:41057`
- lg 48x28, md 44x24, padding 2, radius full.
- On: `#6edb98` (`accent/success-100`), knob right. Off: `#3d4549` (`surface/container-4`).
- Knob 24 (or 20) `#f9fafa` with the knob shadow from section 1.6.
- CSS: `<button role="switch">` and transition the knob with `transform: translateX(20px)`.

**Checkbox** `button/checkbox` `14644:41066`, 24 box (18 glyph)
- Default: outline `#f3f4f6`.
- Active: filled `#f9fafa`, radius 2, dark check.
- Disabled: `#454a50`. Error: `#fd948e`.

**Radio** `button/radio-button` `14644:41075`, 24 (20 glyph)
- Idle: ring `#f3f4f6`.
- Active: ring plus 10px dot, `#f9fafa`.
- Disabled.

**Login buttons** `2337:3231`: Google, Apple, Facebook, Docomo, Line, 420x48 (desktop width; stretch on mobile). **Payment buttons** `1656:3350`: Apple Pay, Google Pay, PayPal (154x48).

**Deprecated**
- `.mobile/button` `2200:6970` (sizes default 48, sm 40, xs 32; primary, secondary, tertiary, subscribe; default/tap/disabled) is marked **"will be deleted Oct 30 2026"**. Do not use it.
- `.desktop/button` `2332:2857` and the `.tv/button/*` sets are legacy.
- `ic-placeholder` is marked **"Do not use"**. It only marks icon slots.
- Kayo-branded variants exist; ignore them for DAZN.

### 2.2 Avatar (page `Avatar` 1333:183)

The page note says avatars are split into 4 types by context: **topNav (+ topNav warning)** for quick identity and account access, **Profile & Settings**, **Choose your avatar**, and **Public view**. Each type should only be used in its own context.
- `avatar/topNav` `14532:39052`
  - Mobile/tablet size is **32** (desktop 36). The image is 24 inside a 2px progress ring.
  - Ring track: `#f9fafa33`. Progress arc: gradient, or the team colour when `Favorite team=True`.
  - States: Unregistered/logged-out, Logged in, Logged in + favourite team.
  - Notification: 12px `#d12424` dot, top-right, 2px gap (cutout mask).
- `avatar/topNavWarning` `14532:39086`: same, with an orange warning cutout (`#ffae36`).
- `avatar/publicView` `14532:39121`: sizes 96 / 52 / 48 / 32 / 24, favourite team true/false.
- `avatar/profileSettings` `14532:39154` is 96. `avatar/choose` `14532:39193` is 70.
- Atoms: `.Avatar/NN` with types Initials, Loading, Competition, Host. Initials are a circle with `#080e12a3` background and Bold 14 `#f9fafa` letter. `.Progress indicator/NN` has values 0-100%.
- Legacy: `.mobile/avater` `1343:12` (32px: new, 0-100%, image) and `.desktop/avater` `2200:2`.
- HTML/CSS: `<span class="avatar">` 32x32, with an `img` inset 4px and `border-radius:50%`. The ring is an SVG circle with `stroke-width:2`. The dot is absolutely positioned at top-right.

### 2.3 Divider (page `Divider` 677:8311)

`divider` `691:2683` (344 wide in the sample, use 100%):
- `no-text`: 1px `#3d4549`.
- `with-text`: two lines, gap 12, centred "or" in Bold 12 ls 1% `#8d9295`.
- `brand-line`: 2px gradient on `brand/primary #f7ff1a`.
- `gold-line`: 2px `#fbed7d` to `#f2af3d`.

`separator` `14650:42506`: Dot 4x4, DotTV 6x6, Line 4x20 (vertical). Use it between inline items such as footer links and meta.

### 2.4 Slide dots (page `Slide dots` 155:4152)

New `Slide dots (non-tv)` `14576:95323`, with the property `Autoplay=True/False`. Description: "Allow designers/developers to customize the slider without detaching overrides."
- Dots are 8x8, radius full. Inactive: `#74808a6e` (`fill/overlay-5`). Active: `#f3f4f6`.
- Autoplay: the active dot becomes a 32x8 pill with an inner fill animating from start to end (`.Autoplay` `14576:95338`).
- Container height 44 (touch area), radius 6. Atom: `.dots` `15214:19599`.
- Legacy `.slide-dots-default` `161:4701` and `.slide-dots-autoplay` `161:7646` take `dots-amount` 2..8+ and `selected`. They are marked "Master components, Don't touch".
- Used under the mobile hero slider (example `679:11027`).

### 2.5 Dot notifications (page 14576:65360)

`.NotificationDot` `14576:77187`: sizes 6, 8, 10, 12, 14, 16. Colour `#d12424` (`semantic/state/surface/default`), circle.

Rules from the spec frames:
- **On an icon**: anchored top-right, with the centre on the corner. Icon 16-20 gets a 6px dot, 24 gets 8, 32 gets 10, 48 gets 12.
- **On an avatar** (32 or 36): 12px dot, 2px gap, top-right.
- **On a button**: top-right, 4px offset. 32-high button gets 12px (one table says 10), 40 gets 14, 48 gets 16. Gap 2.
- **On a tab**: 8px dot. Its bottom edge aligns with the top of the label and its left edge with the label's right edge, outside the text.

Wrappers: `.Button NotificationDot` `14576:77220`, `.Tab NotificationDot` `14576:77209` (Line / XL), `.IconNotificationDot_right only` `14576:77309` (20 / 32). TV variant: `Icon NotificationDotTv`.

### 2.6 Segmented control (page `Segment button` 2449:5371)

`Segmented Control` `2449:7920`: `Segments=2|3`, `Selected=1..3`, 370x40.
- Track: `#0c161c` (`surface/container-1`), radius 9 (about 10), padding 2 4.
- Segments share the width equally.
- Selected: height 32, radius 6, background `#f9fafa29` (`fill/overlay-4`), label Bold 14 ls 1% `#f9fafa`.
- Unselected: transparent, label Bold 12 `#f9fafa`. Disabled text token `#4d5457`.
- `_Selected Button` atom `2449:16059`: selected variant uses `#242d33`.

HTML/CSS: `<div role="tablist" class="seg">` with `display:grid; grid-auto-flow:column; grid-auto-columns:1fr`.

### 2.7 Label (page `Label` 2:34)

New set **Labels/Across_all_devices (NON-TV)** `14954:5416`. Use `device=mobile/tablet` (height 20; desktop 24). The page says the label component is "now organized into 6 categories".
- Base spec: `display:inline-flex; align-items:center; gap:6px; height:20px; padding:0 6px; border-radius:2px`. Text is `label/xs` Bold 12, ls 1%, UPPERCASE.

| Label (mobile id) | Background | Text | Usage (from Figma) |
|---|---|---|---|
| live-default `14954:5471` | `#d12424` | `#f9fafa` "LIVE" | Events as they happen |
| live-timer `14954:5473` | `#d12424` | LIVE + 4px dot + "00:00" | Live status with time ticker (match in progress) |
| present-timestamp `14954:5477` | `#f7ff1a` | `#080e12` | Upcoming event today at the noted time |
| future-timestamp `14954:5481` | `#f9fafa` | `#080e12` | Upcoming events starting the following day |
| past-timestamp `14954:5479` | `#f9fafa` | `#080e12` | Past event (not today), optionally with year |
| pay-per-view `14954:5483` | gold gradient | `#080e12` "PPV" | Pay-per-view content |
| locked-content `14954:5485` | `#f9fafa`, 20x20 | 16px lock icon `#080e12` | Content locked, PPV option |
| age-16-plus / age-18-plus `14954:5489` / `5487` | `#3d4549`, 20x20 | "16" / "18" `#f9fafa` | Age rating |
| gift `14954:5491` | `#02321f` | `#f9fafa` | Gift |
| strong-bandwidth `14954:5493` | `#02321f` | `#6edb98` "10 MB/S" | Good connection |
| low-bandwidth `14954:5501` | `#460209` | `#fd948e` "2 MB/S" | Poor connection, expect reduced quality |
| media `14954:5495` | pill, radius full, `#f9fafa1f` | `#f9fafa` | Technical media attribute |

- **Media labels** (`mobile-tablet/media-label` `14954:5395`): pills, radius full, height 20, padding 0 6, `#f9fafa1f`, Bold 12. Values: CC, UHD, 5.1, HDR, Language (+N), Highlights. **FanZone** `14954:5408` has a 20px gold-gradient FanZone logo plus "FanZone" (not uppercase), padding 0 8 0 6, gap 4. Its usage note: "FanZone features are available during streaming."
- **Feature labels, mobile only** (`Label` `14954:5861`): `New` is a pill, height 20, padding 0 6, background `#f7ff1a`, dark text. `Beta ai` is a pill with a 1px gradient outline (`#8923a0` to `#f1a322` to `#fffa00`).
- **Saving labels** `Label/Savings` `14954:5833` (md 20, lg 24): 16px discount icon plus "Save 20%" in Regular 12 ls 1% `#6edb98`, no background. Used in acquisition, payment and my account.
- **Badge** `Label/Badge` `14954:5842` (lg 20, sm 16; Side Left/Right): gold gradient, padding 0 12, gap 4, 16px icon, "MOST POPULAR" Bold 12 UPPERCASE `#060606`. Used on acquisition cards.
- Legacy: `.mobile/label` `2337:6527`, `.mobile/media-label` `130:3294`, and the `.tv/`, `.tablet/`, `.desktop/` sets.

### 2.8 Text field (page `Text field` 677:7545)

`text-fields` `677:7603`. States: `empty | focused | filled | disable | empty-error | filled-error`. Size 320x56 (stretch to 343 on mobile).
- Field: `display:flex; align-items:center; gap:8px; height:56px; padding:0 16px; border-radius:8px; background:#080e12; border:1px solid #6d7377`.
- Slots: optional leading icon 24, a label/value column, clear button `action-close-circle` 20, optional trailing interactive icon 24, and help text below (gap 10, hidden by default).
- **empty**: label acts as placeholder, Regular 16 `#8d9295`.
- **focused**: border `#ced0d2`. The label floats to the top (Regular 12, ls 1%, `#8d9295`) above the caret line.
- **filled**: floating label plus value in Regular 16 `#f9fafa`.
- **error**: border `#ff8d8d`, optional `ic-error-outline`, help text in error colour.
- **disable**: background `#ffffff1a`, border `#3d4549`, text `#8d9295`.

Related components:
- `phone-number-fields` `12218:361`: same states, with a country code prefix.
- `password-field` `677:7832`: state idle/typing/success/error, hide-password, password-new. password-new shows `.password-validation` `677:11351` with `.validation-icon` `677:11304`, a 16px icon in white/subtle/error/error-subtle/success/gold.
- `PIN input` `834:1023`: 72x72 boxes, radius 8, background `#080e12`, border `#6d7377`. Focused uses border `#ced0d2` and a 32x2 `#f9fafa` caret. Also filled and error.

HTML/CSS: a `<label class="field">` wrapping a column div with the floating label `span` and the `input`. Toggle a `.is-focused` / `:focus-within` class to float the label.

### 2.9 New item list (page 11676:7604)

`Mobile-list-item` `11669:2751`, list example `Mobile-list` `11671:773` (240 wide; a menu-style list).
- `state=Title`: padding 4 24, Bold 12 (`caption/xs-bold`) `#c5c7ca`.
- `state=default`: height 40, padding 8 24, gap 8. Content: 24 sport icon, label Bold 16 `#f9fafa`, and a trailing 24 check when selected.
- `state=Tap`: a rounded (12) background layer behind the row.
- Desktop: `desktop-list-item` `11676:7083`.

### 2.10 Consent toggle (page 12245:48532)

`consent-toggle` `12245:48576`, 375x110.
- Card: radius 12, background `#0c161c`, border 1px `#3d4549`, padding 16, gap 16.
- Inside: copy in `caption/xs-regular` (12/1.52) `#c5c7ca`, for example "Send me offers, events and more from DAZN via SMS", with a 48x28 toggle on the right.
- Under the card: "You can adjust these settings later in My account." in Regular 12 `#c5c7ca`.

### 2.11 Dialog (page `Dialog` 1644:5096)

New `Dialog` `15567:6729`: `Device=Mobile` `15567:6730` (375x812), Tablet, Desktop.
- Full-screen scrim `#080e12a3`, content centred, side padding 16 (bottom 16).
- `wrapper`: 343 wide, radius **18** (`round-corners/radius-xxl`), background `#0c161c`, 1px border `#f9fafa1a`, padding 0 16 16.
- Header: 56 high, with a close `IconButton/NonCTA` 32 (background `#f9fafa0a`) at top-right.
- Content column: gap 24, padding-top 12, centred.
  - Optional 64x64 circle illustration: background `#0c161c`, 2px border `#3d4549`, 40px icon. `.Unsupported icons` `15567:6775` holds Mobile, Tablet, Desktop and Payment-failed icons in white with an orange `#ffae36` accent.
  - Text block, gap 12, centred: title `Heading/h5` Regular 20/1.32 `#f9fafa`; body Regular 16/1.55 `#c5c7ca`; optional error-code row.
  - `Button/Group`: full-width md button (40 high, primary). Stacked or side-by-side via `.mobile/validations-btns-set` `4337:274` (single 40, stacked 92 with gap 12, side-by-side).
- Legacy `.mobile/dialog` `4337:168`.

### 2.12 Scrim (page `Scrim` 14576:94452)

`Scrims` `14576:94455`, `Device=Mobile` `14576:94456`: a 375x812 rectangle filled `#080e12a3` (64%, `fill/scrim`).

Page rules: a scrim is a semi-transparent, full-viewport overlay between the main interface and a foreground element, such as a modal, dialog or bottom sheet. Use it when a surface interrupts the current task, requires focused attention, or blocks interaction with the content underneath. The background must not scroll, the foreground may scroll, and the scrim stays fixed to the viewport.

CSS: `position:fixed; inset:0; background:#080e12a3;` and set `overflow:hidden` on the body.

### 2.13 Sheets (page `Sheets` 21:188)

**Bottom sheet, native** `bottomsheet/native` `595:4574`. Props: `floating-header`, `scrollable`, `has-buttons`. Frame 375x812 including the scrim. Web alternative: `bottomsheet/alt-web` `3119:4345`.
- Sheet: background `#1b2326` (`surface/container-2`), radius 12 12 0 0, anchored to the bottom. The sample is 628 high (content-driven).
- `.Sheet Header` `404:4018`: 48 high, three 48x48 cells, each with 12 padding.
  - Left: optional action (24 icon button, `#ffffff33`).
  - Centre: drag handle 44x4, radius full, `#ced0d2`.
  - Right: close button 24 circle, `#ffffff33`, 16px X.
  - Variants: Actions = None (28 high) / 1 / 2 / with title. Scrollable variants are 124 high and add a title row and divider.
- `.sheet-slot` `31:13222` (375x480): content area, padding 16.
- `.bottomsheet-footer` `384:1332`: background `#1b2326`, padding 16, bottom inset 20.
  - Variants: button-1 (one full-width lg primary, 100 high), button-2-stacked (primary plus secondary, gap 12, 160 high), button-2-side, button-1-icon-1, button-2-icon-1, button-1-icon-2.
  - `scroll=true` adds a top divider.
  - Note: the footer still nests the deprecated `.mobile/button`. Rebuild it with `button/cta` lg.
- Tokens: heading `heading/sm-bold` 18/1.38, body `caption/sm-regular` 14/1.5 `#c5c7ca`, side margin 16.

Other sheets:
- `.sheet-header` `1599:857` (375x56).
- `dynamic-sheet` `3983:825` / `3983:1135`.
- Side sheets (landscape mobile): `sidesheet-one-column` `1599:3666` and `sidesheet-two-column` `1609:13272`, sizes default/lg/xl, 812x375.
- `tablet-sheet/Default` `2400:652`. TV sheets are out of scope.

### 2.14 Tooltip (page `Tooltip` 2530:2)

New **Tooltip** `15466:8514`: `Arrow position = top | right | bottom | left`, 328 wide. It is **light themed**.
- Body: background `#ffffff`, radius 8, padding 16, gap 8.
- Content column, gap 16:
  - Title: `caption/sm-bold` 14/1.5 `#080e12`.
  - Description: `caption/sm-regular` 14/1.5 `#3d4549`, gap 4 under the title.
  - Buttons slot: sm buttons (32 high, padding 6 8), for example primary plus a light tertiary with `#0c1216` text.
- Close: `IconButton/NonCTA` 24 with a 20 X in `#080e12`, top-right.
- Arrow: `.indicator` 24x10 white triangle. Positions top, right, bottom, left, plus edge variants.
- Elevation token: `below/elevation-10`.

**Deprecated:** `.mobile-desktop/tooltip` `2530:3917` (arrow-position x skip x action) and its atoms `.base/content`, `.base/indicator`, `.indicator` are titled **"This component will be deleted on Nov. 30th 2026"**.

### 2.15 Toast (page `Toast` 4402:1205)

`mobile-desktop/toast` `4402:1208`, 368 wide in the master (use `calc(100% - 32px)` on mobile).
- Background `surface/container-3 #242d33`, radius 8, padding 16.
- Title: `button/md` 14 Bold `#f9fafa`.
- Description: `caption/sm` 14/1.5 Regular `#c5c7ca`.
- Actions: sm buttons (12 Bold), primary (`#f9fafa` / `#080e12`) and tertiary (`#f9fafa` text).

### 2.16 Tiles and Rails (page 9895:616)

**mobile/tile** `9895:1101`. Type `default` `9895:1102` / `live` `9895:1122` / `live-tv` `9895:1145`. 320x300, vertical, gap 12.
- `tile-image`: 320x180 (16:9), radius 10, `object-fit:cover`.
  - Top overlay row: labels at padding 8 8, gap 6 (for example age `18` plus `FUTURE`, or `LIVE`).
  - Top-right 44x44 hit area holding a 32 circle icon button with `#ffffff33` background and a 20 bell (`ic-Notification-outline`).
  - **live**: 4px bar at the bottom of the image, track `#f9fafa`, progress `#d12424`.
  - **live-tv**: also a row with padding 12, gap 6: 14 play icon plus "1 hr 21 min left" Bold 12 `#f9fafa`.
- `Tile Text`, vertical, gap 12:
  - Title Bold 16 `#f9fafa`.
  - Meta Bold 12 ls 1% `#c5c7ca` (gap 12 under the title).
  - Right: 44x44 "more" area with a 16 kebab icon.
  - `mta` row, gap 6, of `.mta-tile` `9895:1551` chips: height 21, radius full, background `#242d33cc` (80%), padding 6 8, gap 4, 9px icon `#b3b9bb` (`ic-switch-content`, `ic-language`, `FanZone`), text Bold 12 ls 1% `#c5c7ca`. Examples: "FanZone", "Full Highlights +7", "German + 1", "HDR", "5.1".
- Other mobile tiles:
  - `mobile/promo` `9895:1084`: 320x120, radius 10, image plus bell button.
  - `mobile/show` `9895:1580`: 320x480 poster (2:3), radius 10, then title Bold 16 (513 total).
  - `mobile/competition` `9895:1614`: 200x200, radius 10, then title Bold 16 (233 total).
- Rails, section `mobile/rails` `9895:1648`:
  - `mobile/rail` `9895:1649`: vertical, gap 16. Header Bold 20/1.32 `#f9fafa` (`heading/md`), then a horizontal row with gap 16.
  - Also `mobile/promo-rail` `9895:1656`, `mobile/show-rail` `9895:1663`, `mobile/competition-rail` `9895:1670`.
  - HTML/CSS: `.rail{display:flex;gap:16px;overflow-x:auto;padding:0 16px;scroll-snap-type:x mandatory}`.
- Desktop tile is 256x264. Desktop rails use `.navigation` chevrons 32 (`9895:1824`). TV tiles add selected/focus states.
- A "Production GQA" section flags "Incorrect font weights" in production. Follow the Bold/Regular split above exactly.

### 2.17 Bottom Nav (page 14576:55772)

`BottomNav/Dazn` `14576:61594`, `Device=mobile` `14576:61595`, 375x86. Kayo and Binge brand variants exist.
- Description: "Bottom navigation is slot-based. NavItems can be added, removed or re-ordered per market without detaching the component."
- Container: background `#080e12`, 1px top border `#202327` (`border/full-color/subtle`), padding 8 24 0 24.
- Contents: slot `tabs` (327x44, items spread with space-between), then the iOS home indicator area (34 high, 144x5 radius-100 pill `#afb3b8`).
- NavItem (`.Structure/*`, 48x44), vertical, gap 4, centred: 24 icon plus label Regular 12 ls 1%.
  - Active: icon and label `#f9fafa`. Inactive: `#8d9295` (`text/tertiary`).
  - Boolean props: **Active**, **Show notification** (red dot on the icon's top-right).
- Items available: home, scores, foryou, schedule, betting, news, sport (plus Kayo/Binge items). Default DAZN set: Home, Scores, For you, Schedule, Betting.
- Tablet variant: 768x80.

### 2.18 Drop menu (page 1756:2)

- New `.Dropdown` `15560:9729`, types `My account` and `dropdown/up`:
  - Container: background `#0c161c`, radius 10, padding 6, 1px border `#202327`, shadow `0 4px 8px #080e1229`. Width hugs content (about 194-235).
  - Items `.MenuItem/Sub` `15560:10042`, sizes lg 44 / md 40 / sm 32: padding 8, gap 8, radius 8. Content: 24 icon, label Bold 14 `#f9fafa`, optional 24 checkmark.
  - Hover/selected: background `#f9fafa1f`.
  - Sub-category header: Bold 12 ls 1% `#858b93`, padding 8 6 6 6.
- Mobile menus:
  - `menu/mobile_all sports` `15585:26836` (375x812).
  - `mobile/web_menu_hamburger/default` `15588:31830` and `/all_sports` `15590:32177`.
  - `.list-menu/moble` `15576:18313` and `.list-menu/mobile hamburger` `15588:31666`.
  - Top-nav page: `mbl-menu` `3906:10555` (unregistered, freemium, subscribed, All Sports) with `.menu-item` `3906:10114` (343x48), `.subscription-item`, `.add-on`.
- Legacy `drop-menu` `1756:317`: lg 48 / md 40 / sm 32; type text-only or primary; open/closed; drop-down/up. Also `list-item` `1756:180` (300x48, hover, bottom divider), `.right-value` `7108:688` (checkbox, check or radio on the right) and the desktop mega menu.

### 2.19 Footers (page 4125:103)

Only `desktop/footer` `4125:112` exists (1440x136): a regional links slot (home country, current location, language CTA) plus a links slot (Help, Terms & Conditions, Privacy policy and cookie notice, Imprint, DAZN group, News, Gift cards, Redeem, About us, DAZN(TM)) with separators. **There is no mobile footer component.**

### 2.20 Quick links (page `Quick links (secondary menu)` 15044:8707)

- `rail` `15466:6296`, `Device=mobile` `15466:6297`: 375x44, horizontal scroll, gap 16, padding-left 16.
- First item: `.tab//quick-link/follow` `15466:6259`, a 44 circle with background `#0c161c` and a 24 follow icon in gold gradient (`#f2af3d` to `#fbed7d`).
- Chips: `.tab/quick-link` `15466:6263` (mobile). Height 44 (43), radius 8, background `#0c161c`, padding 0 16 0 12, gap 4. Content: competition logo (hug width, up to 43 high) plus label Bold 16 `#f9fafa`. Examples: NFL Game Pass, Boxing, Football, NHL.TV, LALIGA EA Sports, FIFA+, Misfits Boxing.
- Tablet 52 high, desktop 64.
- Scroll behaviour: in the deep-scroll stage, the quick-links row attaches under the solid header (see 2.22).

### 2.21 Tabs (page `Tabs` 2137:605)

1. **Tabs / Rounded-corners** (newest) `14971:33356`, `device=mobile.tablet` `14971:33357` (375x60).
   - Row: horizontal, gap 8, padding 12 16, horizontal scroll.
   - Item `.structure_Tabs/ Rounded-corners/non-tv` `14971:33336`: height 36, padding 6 16, gap 6, radius 8. Content: 24 icon plus label Bold 14 ls 1%.
   - Default: background `#242d33`, text `#f9fafa`. Selected: background `#f9fafa`, text and icon `#080e12`. Hovered: background `#4d5457`.
   - Examples: Home, Schedule, Highlights, Documentaries, Table, Knockout, Fixtures, Teams.
2. **Tabs (underline)** `1072:1314` (doc copy `1079:14082`; used in product as `Tabs/Underline`).
   - Properties: device, state (`default | hover/pressed | selected | Disable`), tab text, icon-leading and icon-trailing booleans with swaps. Status is "in progress".
   - Mobile item 40 high, padding 12, gap 4, 18 icons, label Bold 14 ls 1%.
   - Default: label `#c5c7ca`, bottom border `#3d4549`. Selected: label `#f9fafa`, bottom border `#fffa00`.
   - Docs: "Tabs work as a navigation component... support up to six items... only the accent color variant is available... interactive."
3. **tabs-nontv (pill / category chips)** `8070:1164`.
   - Sizes sm 32 / md 40 / lg 44. Radius full, padding 0 12, gap 8, 18 icon, label Bold 14.
   - Default: background `#ffffff1a`, text `#c5c7ca`. Selected: background `#ffffff33`, text `#f9fafa`. Focused state also exists.
   - Overflow helpers: `Chevrons` `4470:235` (32 circle) and `Gradients` `4470:244` (edge fade).

`tabs-tv` `11836:41` is TV only.

### 2.22 Top Nav / Headers (page 14576:62219)

- **Navigation/TopNav/Mobile** `14985:40898`, Scroll=False/True, 375x100:
  - Status bar (`iOS/android` `14985:41216`, 50 high: iOS padding 10 0 8, time on the left, levels on the right).
  - Then `.header-mobile`, 375x50: horizontal, padding 0 16, space-between. DAZN logo 32x32 `#f9fafa` on the left. An `actions` slot on the right with gap 20: search 24, cast 24, avatar/topNav 32.
  - **Scroll=False** `14985:40899`: transparent background, overlaying the hero.
  - **Scroll=True** `14985:40902`: background `#080e12`, 1px bottom border `#242d33`. Actions become IconButton/NonCTA 32, an sm primary CTA (for example "Subscribe", 32 high, padding 6 8, radius 8), and an sm secondary icon button.
- `.header-mobile` `14985:40990` content types, each native and web, 50 high unless noted:
  - onboarding
  - landing page (unregistered/logged-out)
  - home (unregistered / subscription logged-in / freemium logged-in)
  - main page
  - sub-page: back chevron 24 plus centred title Bold 16 `#f9fafa` (`14985:41088`)
  - sub-page with avatar
  - acquisition
  - scores-team (144 high)
  - search (56 high)
  - menu open
  - shop
- Scroll behaviour, mobile and tablet, three stages:
  1. Fully transparent over the hero. White logo and icons rely on the hero's dark gradient.
  2. As the user scrolls past the hero, the background fades from transparent to solid.
  3. Deep scroll: the header is solid `surface-default` and the Quick Links row becomes a continuation of the header. On scroll up it detaches again and fades.
  - Desktop has two stages.
- Atoms: `.follow` `14985:41204` (Max 96x36 / Min 36), `.atomFollow` (team / +), `.header_titles`, `.link-desktop`.
- Older sets: `.header-mobile-native` `3843:717` (56 high: unregistered, registered, upgrade, inner), `.header-mobile-web` `3851:1597`, `-scroll` (96).
- Tablet 768x90, desktop 1440x64.

### 2.23 Payment (page 1651:1420)

Desktop-oriented atoms, 452 wide, reusable on mobile at 343.
- `payment options-desktop` `1651:2292`: Debit & credit cards, error, iDEAL, confirm payment, saved cards, Apple Pay, Google Pay, PayPal, Direct Debit.
- `user message payments` `1662:6292`: Error, Error with balance, Success, Warning, Neutral.
  - Card: background `#242d33`, radius 8, padding 12 16 12 12, 1px border in the state colour (error `#ff8d8d`, success `#79e99c`).
  - Title row: 20 icon plus Bold 14 in the state colour.
  - Body: Regular 12, `#f9fafa` or `#c5c7ca`, indented 28.
- `.payment methods` `1651:2036`: card brand logos, large 38x24 and small 32x20.
- `.payment methods` (consent) `1662:6419`: 24 checkbox plus Regular 12 `#c5c7ca` legal copy. Error variant exists.
- `.tooltip` `1651:2243` (+2/+3/+5/+6 more cards) and `OTP` `3171:1384` (empty/filled, 311x282).

### 2.24 Plan (page 1918:6381)

`Plan` `1918:6704`, `type=Default | upsale`, 342 wide, **light theme**.
- `.header`: white, padding 16, title Bold 20 `#080e12`, bottom border `#080e12`.
- Body: `#f9fafa`, padding 0 16, made of `.list item` rows (40 high, padding 4 0, divider `#ced0d2`).
  - `.items` types: text, text+item, total, gift code.
  - Prices come from `.item` (price+month, price, text+date, sale) and `.Pricing` (price, sale). Text is Regular or Bold 14.
- Tokens: success `#147e4a`, interactive link `#006fe8`.

### 2.25 Subscription card (page 1775:4858)

`subscription-card` `1927:13680`, `type=radio-btn | btn` (about 305 wide).
- Variations: `.btn` `1927:12142` and `.radio btn` `1925:9426` (premium/regular x eyebrow x selected), and `.collapse` `2445:2178`.
- Card: background `#080e12`, radius 12, 2px gradient border for premium, padding 16, gap 24.
- Optional `eyebrow` (`1940:28709`, premium/regular/type3): 32 high, gradient background, radius 12 12 0 0, padding 0 12, 20 icon plus Bold 12 `#080e12`.
- Content: title `heading/sm-bold` 18 `#f9fafa`, `.price` (monthly/sale), full-width lg primary CTA, divider.
- `.more info` `1925:9377`: explanatory Regular 14 `#c5c7ca` plus `.bullet` rows (premium with gold check, regular with white check; 16px `.Validetion icon` `1775:6336`).
- Labels: `.labels` `1925:11512`. Gold details use `gold/gold-700 #cfa120`.

---

## 3. Gaps, deprecations and notes

- **Deprecated or scheduled for deletion:**
  - `.mobile/button` `2200:6970`: deleted Oct 30 2026, but still nested in sheet footers and older components.
  - Old tooltip `.mobile-desktop/tooltip` `2530:3917` and its atoms: deleted Nov 30 2026.
  - `ic-placeholder`: "Do not use".
  - Legacy `.mobile/label`, `.mobile/media-label`, `.mobile/avater`, legacy slide dots ("Master components, don't touch"), and the older header sets.
- **Not in the DS:**
  - A mobile footer.
  - Generic card/list-row primitives other than the item list, menu item and list item above.
  - A loading/skeleton state.
  - Chat or reaction components (FanZone-specific UI must be composed from these primitives).
  - Icons are referenced by name (`nav-*`, `action-*`, `social-*`, `ic-*`) but the icon library is not on these pages. See `docs/icons.md`.
- **Two variable libraries coexist** (`component/button/...` vs `components/button/...`, `text/primary #f9fafa` vs `#f8f8f8`). Prefer the `#f9fafa` / `#080e12` set.
- **Light-theme components:** Plan and the new Tooltip. Everything else is dark.
- **Tabs (underline):** its doc table still shows properties "in progress".
- **Extraction note:** Figma refused some read-only plugin reads ("modify file in read-only mode") on a few nodes. Those values came from `get_variable_defs` / `get_design_context` instead. Payment option forms (`1651:2292`) and the full mobile menus were catalogued by structure only, not specced field by field.
