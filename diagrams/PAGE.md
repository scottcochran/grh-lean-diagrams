# The page behind the cards

In the light theme, the page of every poster is `#eeeeee`, 93% white, not white. The number is riemann-diagrams',
carried over with the drawing library, and this document records what it is, why it was kept, and how it measures
on this set.

## Why not white, and where the number comes from

A poster is cards on a page. With a white page, the cards' white interiors and the page are the same colour, and
only the borders say where a card ends. riemann-diagrams adopted the rule that the page should match the mean
luminance of what sits on it, measured it on its own R2 on 2026.11.22 with `tools/measure-page.py`, and got
`#eeeeee`; its `diagrams/PAGE.md` has the method in full. In short: the poster is rendered twice at 1700 pixels
wide, once as it is and once with its page rectangle painted magenta as a mask, and the relative luminance of the
pixels that are not page is averaged and converted back to an sRGB grey.

## The same measurement here

Made on 2026.11.27 on this set's R2, `R2-topics-2026.11.27.svg`:

| | |
|---|---|
| Pixels | 1700 × 1254 |
| Page background | 33.7% of the pixels |
| Content | 66.3% |
| Mean relative luminance of the content | 0.8344 |
| As an sRGB grey | 235.5, which is 92.3% white, `#ebebeb` |
| Mean sRGB value of the content, for comparison | 231.4, which is 90.8% white |

This R2 is more table than card, and measures three levels darker than riemann-diagrams' did. That is within the
step or two its document expects between posters, so the page stays `#eeeeee`: one number for both sets of
posters, which share a library and a palette. The other five posters were not measured. The dark theme is as the
library had it (`#12151b` behind panels of `#1a1e26`).

`rsvg-convert`, which the script renders with, does not read the embedded fonts, so the text in the measured
render is in a system face. The measure is an average over the whole poster and does not turn on that.

## Measuring again

```bash
uv run --no-project --with pillow python tools/measure-page.py diagrams/R2-topics-2026.11.27.svg
```

The script needs `rsvg-convert` on the path. The token is `page` in `BASE`, `diagrams/src/lib.py`.
