---
name: sketch-concept
description: Draw a hand-drawn SVG illustration that explains one technical mechanism or data insight — architecture, concurrency, storage, caching, queues, retries — for a blog post, doc, or slide. Use when asked for an illustration, a hand-drawn or Excalidraw-style visual, or a picture that makes one engineering idea click. Do NOT use for answering in-chat with a text diagram (use show-me), for charts of real data (use dataviz), or for an animated or interactive step-by-step walkthrough of your own system (use mechanism-viz).
---

> Adaptation note (Muse install, 2026-11-22): the bundled scripts/sketch.py helper from the source repo was not copied, per the inert text only install rule. That file provided both the Pen drawing helper used in the original step 3 and the automated checker used in the original step 4, so both steps are rewritten below in prose: draw the SVG directly following the glyph, palette and label rules, and run the check as a manual review. References to Pen, page() and TOKENS_CSS in the source text are therefore dangling and are removed or reworded here.

# sketch-concept

One figure, one idea, in the notation the reader already knows, drawn with a wobbly pen. Draw it as a
static SVG by hand, then check it by eye at phone and desktop width, in light and dark mode.

## Steps

1. **Choose the story.** Write the picture as `actor → decision or absence → visible consequence`, e.g. a file
   read → one chunk is missing → only that chunk is fetched. Contrast is the lesson → a before/after pair, or
   columns that differ in one place. One data path → three objects, left to right. Layers are the lesson → a
   stack, top to bottom. A trend is the lesson → its shape, hand-drawn, without real values. Done when the line
   names one consequence a reader can point at.
2. **Pick the glyphs.** The field has a standard notation → draw it: the reader's mental map is already built
   from it, and a metaphor makes them translate. It has none → one physical metaphor per kind of thing, reused
   for every instance. Done when each glyph is the usual one or a consistent metaphor, and the claim shows in
   the composition (a colour, a position, a missing item), not only in the caption.

   | Thing | Glyph | Drawing note |
   |---|---|---|
   | container | box standing on a shared host-kernel bar | plain rectangle |
   | VM, microVM | dashed boundary around the app and its own guest-kernel strip | rectangle with a dashed stroke |
   | disk, object storage | cylinder | cylinder shape |
   | memory, page cache | module with pins | rectangle with pin ticks along one edge |
   | queue | row of slots | one rectangle per slot |
   | request or data flow | straight arrow; one big curved arrow for retry, timeout or feedback | straight or curved arrow path |
   | more of the same | three dots | three dots |

3. **Draw.** Write the figure as a single self-contained SVG element (no style block or script inside it)
   that can paste into any page. Worked example in prose: two containers stand side by side on a wide
   host kernel bar at the bottom; to their right, a dashed boundary encloses a third app sitting on its
   own guest kernel strip; the caption states that the containers share the host kernel while the
   microVM brings its own. Follow these rules while drawing:

   - Units are CSS px at full size, and later elements paint on top of earlier ones. Centre each label in
     its box, at the box middle plus about a third of the label size, and give every label only the room
     its box actually has.
   - Start the viewBox near 360 wide: a 375 px phone gives the figure about 343 px, and 14-unit labels must
     still render at 11 px or more.
   - Colours are palette names: `paper ink ink-2 wash card lid sky sky-2 lemon ochre coral lavender`. Ink reads
     on every fill in both modes; muted `ink-2` only on paper, wash and card. Use four or five fills, give each
     one meaning (lemon = shared), and name that meaning in the caption.
   - Labels are a word or three; sentences go in the caption. No gradients, logos, glossy UI or second claim.
   - Patrick Hand and Virgil draw Latin script only. For CJK or another script, add a hand font that covers it
     and load it from the host page.
   - The figure falls back to the light palette on its own; a host page that supports dark mode should
     restyle the palette colours for dark mode so the figure follows the page theme.

   Done when every label fits its box, the figure alt text states the claim, and the drawing is fixed and
   reproducible rather than regenerated differently each time.
4. **Check.** Review the figure twice in prose: once on its own page, then on the page that embeds it,
   whose column, fonts and theme are what readers see. View or screenshot both at phone width (about
   375 px) and desktop width, in light and dark mode, and work through this checklist. Change the drawing,
   not the check:

   - any label too wide, overlapping or past the edge: shorter words first, then move or widen the box;
   - any text rendering below 11 px: fewer, larger labels or a narrower viewBox, never smaller text;
   - weak contrast: use ink, or muted text only on paper, wash and card;
   - a font missing, or characters no loaded font has: load a font that covers them;
   - drawing past the viewBox: widen the viewBox;
   - figure unchanged in dark mode while the page changes: give the host page dark mode palette values.

   Then read the four views directly: arrows point the way the system moves, and the claim reads at
   375 px. Done when every checklist item passes on the figure page, nothing on the embedding page view
   is wrong with your figure, and the views show the story line from step 1.

## Optional: an image-model draft

When an image-generation tool is available and the composition is still open, a draft can settle it. The final
figure stays hand drawn SVG: generated text and notation drift. Treat any reference image as style only.

```text
Use case: infographic-diagram
Primary request: Explain [one mechanism] as [the story line from step 1].
Subject: [left / centre / right objects, each in its field's standard notation].
Style: hand-drawn systems sketch; thick wobbly ink outlines; handwritten lettering; flat colours on paper;
generous whitespace; palette [up to five colours].
Text (verbatim): "[label 1]"; "[label 2]".
Constraints: one takeaway; every label legible; no gradients, logos, watermark, dashboards or photorealism.
```
