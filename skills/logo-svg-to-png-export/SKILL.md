---
name: Logo SVG to PNG export
description: Turn a hand-drawn logo sketch into a vector drawing, render it to
  PNG, and verify the tails against the reference. Use when a logo or icon is
  drawn from a sketch and must be exported as SVG and PNG.
---

## Procedure

1. Trace the reference first. Read the sketch image and write down the key points of each stroke: the start, the turns, and the two ends. Keep the traced points in pixel coordinates of the sketch.
2. Write the logo as an SVG file in a dedicated output folder, not in the sketch folder. Use a viewBox and set width and height equal to it. Use `stroke-linecap="round"`, `fill="none"`, and a stroke width of about 4% of the canvas width. Draw the loops as cubic Bezier paths (`C`) with smooth joins.
   - Keep the shape generator in a script in a separate folder from the output. Run the script with the file paths as arguments.
   - Why: the output folder then holds only deliverables, and the generator can be rerun without mixing files.
3. Render to PNG. Prefer `rsvg-convert in.svg -o out.png`. If it is not installed, check with `command -v rsvg-convert` and fall back to `sips -s format png in.svg --out out.png`.
   - Why: the fast renderer is more accurate for strokes; `sips` is always present on macOS.
4. Check the render against the reference, especially the ends and tails. Look at the image and confirm:
   - Exactly two ends.
   - Both ends curl in the same direction as the loops.
   - No end sticks out opposite to the flow.
5. If a tail is wrong, change only that tail's control points with a targeted edit (for example `sed` on the exact path segment), then re-render. Do not add loops to fix a tail problem.
   - Why: small shape changes on the ends fix the look far more than extra loops, and extra loops make small sizes busy.
6. Repeat steps 3 to 5 until the tails match. Then check the mark at small size (about 48px) to confirm it still reads.

## Pitfalls

- Do not edit the sketch or the reference file; it is input only. Why: the reference must stay unchanged for comparison.
- Do not put a background in the SVG when a transparent result is wanted. Why: a white mark on a white preview becomes invisible, so keep the background transparent and omit the rect.
- Do not give the mark text, letters, or a face. Why: the mark must not read as a letter, a symbol, or a character.
- Do not assume the sketch is attached when the message says it is not. Why: if the reference is missing, ask for it rather than inventing the tails.
- Do not run the chain of renders as a long single script that hides intermediate images. Why: each render needs a visual check before the next change.

## How the result should look

- Deliver an SVG and a PNG, with the same geometry in both.
- Use a single-color white mark on a transparent background unless the user asks for a colored background.
- Keep the loops loose and hand-drawn, with a clear open space near the middle.
- Keep the outline taller than wide, fuller at the top, and narrowing toward the bottom.
- The mark must not look like a letter Q, an @ sign, an ear, or a neat spiral.

## Check before reporting

- Compare the final PNG to the reference and state, in one line, whether each end matches.
- Confirm the PNG has a transparent background (alpha channel) and the expected pixel size.
- Confirm the mark reads at about 48px.
- If a check fails, say which end is off and what changed. Do not report success on an unverified render.
- Attach the SVG and PNG only after the checks pass.
