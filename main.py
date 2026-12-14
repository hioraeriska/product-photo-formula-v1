"""Write the product-photo prompt formula to entry.txt.

The formula locks every photographic decision as a fill-in slot
(product, surface, backdrop, angle, distance, lens, aperture, key
light, fill ratio, shadow, Kelvin, style) and shows one filled
example, so a seller swaps one or two words per new product.
"""

import os

ENTRY = (
    "FORMULA: Studio e-commerce photo of [PRODUCT] on [SURFACE], "
    "[BACKDROP] seamless sweep, [ANGLE] view from [DISTANCE]cm, "
    "[LENS]mm macro at f/[APERTURE], [KEY LIGHT] from upper-left, "
    "[FILL] opposite at [RATIO] ratio, [SHADOW] contact shadow, "
    "[KELVIN]K white balance, [STYLE] retouch, centered, no props, no text.\n"
    "EXAMPLE: Studio e-commerce photo of a matte-black wireless earbud case "
    "on brushed slate, warm-gray seamless sweep, three-quarter high view "
    "from 35cm, 100mm macro at f/11, 60x90cm softbox from upper-left, "
    "white bounce card opposite at 2:1 ratio, soft short contact shadow, "
    "5500K white balance, clean commercial retouch, centered, no props, no text."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
