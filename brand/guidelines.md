# Eventor logo guidelines

The logo is a solid square with an E cut out of it. In the pocket of the E there is an orange dot. The dot is the event that leaves the letter.
The E is a hole, so the ground shows through it. The dot is a separate orange circle on the square.

## Colours

Eventor has no palette file. The colours are chosen for this kit. Orange is not used by the other zoxon projects.

| Use | Square | Dot | Contrast |
|---|---|---|---|
| Light ground (`#ffffff`) | `#111827` | `#fb923c` | square 17.7:1 on white, dot 7.8:1 on the square |
| Dark ground (`#111827`) | `#f3f4f6` | `#fb923c` | square 16.1:1 on the ground, dot 2.1:1 on the square |
| App icon, avatar | `#111827` | `#fb923c` | E `#f3f4f6` on the square 16.1:1, dot 7.8:1 |
| One colour, print | `#000000` | none (a hole) | 21:1 on white |
| One colour, on a photo or a dark ground | `#ffffff` | none (a hole) | 18:1 on `#111827` |

The rule is short:

- **On a light ground the square is `#111827` or black.**
- **On a dark ground the square is `#f3f4f6` or white.**
- **The dot is `#fb923c` in both colour versions.** In the one-colour versions it is a hole.

On a light square the dot is only 2.1:1. This is an accent, not text, and the E carries the meaning. Do not make the dot darker: it must stay the same orange everywhere.

## Files

| File | Use |
|---|---|
| `svg/symbol-ink.svg` | Light grounds. |
| `svg/symbol-pale.svg` | Dark grounds. |
| `svg/symbol-white.svg`, `svg/symbol-black.svg` | One colour: photos, print. The dot is a hole. |
| `svg/symbol-pixel-ink.svg`, `svg/symbol-pixel-pale.svg` | Exactly 16, 32 or 48 px. Drawn on a 16 x 16 pixel grid: the edges are sharp. |
| `svg/favicon.svg`, `favicon.ico` | Browser tab. The mark is a tile already, so it has no extra tile. The SVG follows the browser theme. |
| `svg/app-icon.svg` | Full square tile with a light E and an orange dot. The platform rounds the corners. |
| `svg/app-icon-rounded.svg` | Tile with rounded corners, for the README header only. |
| `png/avatar-512.png` | GitHub avatar. |
| `png/apple-touch-icon-180.png` | Apple touch icon. It has a solid ground on purpose. |

## Size and clear space

- Use the main cut from 40 px up.
- At exactly 16, 32 or 48 px (or a whole multiple) use the pixel cut. In the pixel cut the arms of the E and the gaps are 2 pixels, and the dot is 2 x 2 pixels.
  Do not show the pixel cut at other sizes, or large.
- Smallest size: 16 px.
- Clear space: keep free space of one quarter of the mark width on every side.

## Do not

- Do not remove the dot. The dot is the idea of the logo.
- Do not move the dot out of the pocket, and do not make it bigger. Its radius is 10 units on a 200 grid, and the arms are 20.
- Do not move the E to the middle of its box. It is placed by eye: half way between the middle of its box and its centre of mass.
- Do not round the corners of the mark. Sharp corners are part of the shape.
- Do not add a gradient, a shadow or an outline.
- Do not use a colour that is not in the table above.
- Do not put the name in a font and call it a wordmark. The logo has no wordmark.
