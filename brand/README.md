# The Hemogen brand

The mark is a slice of bone with blood cells in the marrow. `slice.svg` is the mark, `logo.svg` has the
name beside it, and `app/hemogen.ico` is the Windows icon.

Hemogen is what makes blood, and marrow is where that happens. The editor was called Marrow before, so the mark and its colors
stayed.

| Color | Hex | Where |
|---|---|---|
| Bone | `#f3e9db` | The start screen's rail and the panels in light mode |
| Marrow | `#a3182c` | The logo's center, the cursor, the selection and the main button |
| Cell | `#ea8fa1` | Blood cells. In dark mode the accent is close to this |
| Deep marrow | `#4a0d17` | The status bar, the name, and the rail in dark mode |

Red means the brand, so errors are orange, and always come with a dot or a cross. The full palettes are
in `parts/look/palette.blood`.

The app draws the logo itself. `python brand/shapes.py` makes its numbers, the SVG files and the icon
from the outlines in that script and the letters in `name.svg`. The letters are Fraunces, turned into
outlines. The font is under the SIL Open Font License.
