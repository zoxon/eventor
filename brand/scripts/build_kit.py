#!/usr/bin/env python3
"""Build the Eventor logo kit (concept 9: a square with an E cut out, an orange dot in the pocket of the E). Standard library only.

Edit the PALETTE block to change a colour, then run: python3 build_kit.py   (writes ../svg).

The mark is a solid square with an E cut out. The dot in the pocket of the E is a hole too: it is the event that leaves the letter.
The dot gets its own colour (orange), so the mark has two colours: the square and the dot.
Optical placement. The centre of mass of the E and the dot is 8.3 units left of the middle of the E box (the spine is heavy). The letter
stands half way between the two, so it is moved 4.2 units to the right. On the 16 pixel grid it is not moved: a pixel is a whole unit.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'svg'
PALETTE = {
  'ink': '#111827',        # the square on light grounds
  'pale': '#f3f4f6',       # the square on dark grounds
  'dot': '#fb923c',        # the dot on light grounds: the dark-ground orange, because the dot sits in the dark square (7.8:1)
  'dot_pale': '#fb923c',   # the dot on dark grounds: the same orange (it sits in a light square there, 2.1:1)
  'letter': '#f3f4f6',     # the E in the app icon and the avatar
}


def f(v):
  return ('%.1f' % v).rstrip('0').rstrip('.')


def poly(points):
  return 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in points) + 'Z'


def rect(x, y, w, h):
  return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)])


def circle(cx, cy, r):
  return f'M{f(cx - r)} {f(cy)}A{f(r)} {f(r)} 0 1 1 {f(cx + r)} {f(cy)}A{f(r)} {f(r)} 0 1 1 {f(cx - r)} {f(cy)}Z'


def e_letter(x0, y0, s, gap, w, mid):
  """The E as one outline: arms of `s`, gaps of `gap`, the middle arm `mid` long."""
  y1, y2 = y0 + s + gap, y0 + 2 * (s + gap)
  return poly([(x0, y0), (x0 + w, y0), (x0 + w, y0 + s), (x0 + s, y0 + s), (x0 + s, y1), (x0 + mid, y1), (x0 + mid, y1 + s),
               (x0 + s, y1 + s), (x0 + s, y2), (x0 + w, y2), (x0 + w, y2 + s), (x0, y2 + s)])


# Main cut on a 200 grid, from 40 px up. The arms are 20, the gaps are 28, the E is 100 x 116, the dot has a radius of 10.
# (The arms were 24 and the gaps 24 until 2026-11-27: the weight check against the other zoxon logos showed that the E was a dense block.)
SHIFT = 4.2                                             # the optical shift to the right
EX, EY = 50 + SHIFT, 42
LETTER = e_letter(EX, EY, 20, 28, 100, 64)
DOT = (EX + 64 + 14 + 10, EY + 20 + 28 + 10, 10)        # in the pocket, level with the middle arm
MAIN = rect(0, 0, 200, 200) + LETTER + circle(*DOT)     # the E and the dot are holes (even-odd): the one-colour versions
BASE = rect(0, 0, 200, 200) + LETTER                    # the square with the E only: the colour versions draw the dot on top

# Pixel cut on a 16 x 16 grid for exactly 16, 32 and 48 px. Every coordinate is an integer, so every edge is sharp.
# The E is 8 x 10 pixels, arms and gaps 2 pixels (as in the main cut), the dot is 2 x 2.
PIXEL_E = e_letter(4, 3, 2, 2, 8, 5)
PIXEL = rect(0, 0, 16, 16) + PIXEL_E + rect(10, 7, 2, 2)   # one colour
PIXEL_BASE = rect(0, 0, 16, 16) + PIXEL_E

CRISP = ' shape-rendering="crispEdges"'


def svg(inner, root='', box='0 0 200 200'):
  return f'<svg xmlns="http://www.w3.org/2000/svg" {root}viewBox="{box}">{inner}</svg>\n'


def tile(d, colour, extra=''):
  return f'<path{extra} fill="{colour}" fill-rule="evenodd" d="{d}"/>'


def write(name, text):
  OUT.mkdir(parents=True, exist_ok=True)
  (OUT / name).write_text(text, encoding='utf-8')


ink, pale, dot, dot_pale, letter = (PALETTE[k] for k in ('ink', 'pale', 'dot', 'dot_pale', 'letter'))
dot_main = f'<circle fill="{{c}}" cx="{f(DOT[0])}" cy="{f(DOT[1])}" r="{f(DOT[2])}"/>'
dot_pixel = '<rect fill="{c}" x="10" y="7" width="2" height="2"/>'
T = '<title>Eventor</title>'
write('symbol-ink.svg', svg(T + tile(BASE, ink) + dot_main.format(c=dot)))
write('symbol-pale.svg', svg(T + tile(BASE, pale) + dot_main.format(c=dot_pale)))
write('symbol-white.svg', svg(T + tile(MAIN, '#ffffff')))
write('symbol-black.svg', svg(T + tile(MAIN, '#000000')))
write('symbol-pixel-ink.svg', svg(T + tile(PIXEL_BASE, ink, CRISP) + dot_pixel.format(c=dot).replace('<rect', '<rect' + CRISP), box='0 0 16 16'))
write('symbol-pixel-pale.svg', svg(T + tile(PIXEL_BASE, pale, CRISP) + dot_pixel.format(c=dot_pale).replace('<rect', '<rect' + CRISP), box='0 0 16 16'))
# Favicon: the mark is a tile already, so it has no extra tile. It follows the browser theme. The rules use #fav so they stay inside the file.
css = (f'#fav .t{{fill:{ink}}}#fav .d{{fill:{dot}}}@media (prefers-color-scheme:dark){{#fav .t{{fill:{pale}}}#fav .d{{fill:{dot_pale}}}}}')
write('favicon.svg', svg(f'<style>{css}</style>{T}<path class="t"{CRISP} fill-rule="evenodd" d="{PIXEL_BASE}"/><rect class="d"{CRISP} x="10" y="7" width="2" height="2"/>',
                         'id="fav" ', '0 0 16 16'))
# App icon: a full square (the platform rounds the corners), the E is light, the dot orange. The rounded tile is for the README header only.
tile_icon = f'{T}<rect{{R}} width="200" height="200" fill="{ink}"/><path fill="{letter}" d="{LETTER}"/>' + dot_main.format(c=dot_pale)
write('app-icon.svg', svg(tile_icon.replace('{R}', '')))
write('app-icon-rounded.svg', svg(tile_icon.replace('{R}', ' rx="44"')))
print('wrote the kit to', OUT)
