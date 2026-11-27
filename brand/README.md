# Eventor brand

The logo of Eventor: a solid square with an E cut out of it, and an orange dot in the pocket of the E.
Use `guidelines.md` for the rules. Use this file to find the files and to understand the choices.

## What is here

| Path | What it is |
|---|---|
| `svg/` | The logo files: colour for light and dark grounds, pixel cuts, one colour, favicon, app icon. |
| `png/` | PNG exports: avatar 512, Apple touch icon 180, the symbol from 16 to 1024 px. |
| `favicon.ico` | Icon with 16, 32 and 48 px, from the pixel cut. |
| `readme-header-light.svg`, `readme-header-dark.svg` | The README header as an image, one file for each GitHub theme. |
| `social-preview.png`, `social-preview.svg` | The GitHub social preview, 1280 x 640 px. The SVG is the source. |
| `guidelines.md` | Usage rules. |
| `preview.html` | The logo in real contexts. Open it in a browser. |
| `scripts/` | `build_kit.py` builds `svg/`. |

## Quick use

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="brand/readme-header-dark.svg">
  <img src="brand/readme-header-light.svg" width="520" alt="Eventor: create custom events and register listeners">
</picture>
```

- **GitHub avatar:** upload `png/avatar-512.png`.
- **GitHub social preview:** upload `social-preview.png` by hand (Settings, General, Social preview). GitHub has no API for it.
- **Favicon:** `svg/favicon.svg` and `favicon.ico`. Link the SVG first: it follows the browser theme.

## Rebuild

Change a colour in the `PALETTE` block of `scripts/build_kit.py`, then run:

```bash
python3 scripts/build_kit.py
```

`build_kit.py` needs only Python 3. The PNG files, `favicon.ico`, the README headers, `preview.html` and the social preview
come from the `design-logo` skill of the `design` plugin.

## Decisions (2026-11-27)

Eventor had no logo. The name is "event" and "creator". The library creates custom DOM events and registers listeners.

**The mark:** the E of the name, cut out of a square, with a dot in the pocket of the E. The dot is the event: the letter creates it, and it leaves.
The square is the same form as the other zoxon projects (nux, axiom, mater, lui, littera), so the logos are a family.

**Details:**

- The arms of the E are 20 units on a 200 grid, the gaps between them are 28, the E is 100 x 116, and the dot has a radius of 10. The arms were 24 and the gaps 24 until 2026-11-27. A check of the line weight against the other zoxon logos showed that the E was a dense block, so the arms were thinned and the gaps opened (about 19 percent of the mark box).
- The E is placed by eye. The centre of mass of the E and the dot is 8.3 units left of the middle of the E box, so the E is moved 4.2 units to the right.
- A pixel cut of the E for 16, 32 and 48 px: arms and gaps of 2 pixels, a dot of 2 x 2 pixels.
- The dot is a separate circle, not a hole, in the colour versions. A hole under the dot left a thin dark edge in the social preview.

**Colour:** a dark square (`#111827`) or a light square (`#f3f4f6`) with an orange dot (`#fb923c`). The dot has the dark-ground orange in both versions.
The first choice for the dot on a light ground was `#ea580c`. It was changed to `#fb923c` because the dot sits in the dark square, where it has 7.8:1.

**Not chosen, and why:**

| Concept | Reason |
|---|---|
| Wi-Fi arcs, rings, a share icon, an export arrow, a bolt | Common icons of other things (Wi-Fi, a target, share, export, power). |
| Balloons, bubbles, a bunch | The idea of the event that floats up is good, but a balloon reads as a party or a map pin, and the string is thin at 16 px. |
| A megaphone, a letter, a chat message | Common icons of announcements, e-mail and chat. |
| A ticket, a postage stamp, a sticky note | They carry an object, not the name. The E in them is the same idea as the chosen mark. |
| One domino, dominoes | The chain is a good idea, but the shapes read as a game or as three slashes. |
| A light cone, a Venn diagram, a Petri net, an event horizon, a timeline | They are the real notation of an event in science, but they have no link to the name, and most of them read as other things. |
| The open e, with or without the dot | The open e reads as the old Internet Explorer logo. |
| An E of dots | It reads as a dot-matrix display, and the dots merge at 16 px. |

## Open checks

- Search for similar marks before public use. An E in a square is a common shape.
- Check the trademark "Eventor" separately. The name is common.
- Check the favicon in a real browser tab, light and dark.
- Not tested: the shelf test next to other event libraries (EventEmitter, mitt, nanoevents), the colour-blind view, the white version on photos, print.
- The dot is 2.1:1 on the light square (the dark-ground version). It is an accent and the E carries the meaning, but check this with the owner.
- The mark has no wordmark. The README header and the social preview use plain system-font text, not outlines.
