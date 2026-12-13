# Exact Local Image Patch

## Choose patching over redrawing

- Use this method when the user supplies an image and asks for a small local change with exact dimensions, untouched areas, or preserved text.

- Prefer a programmatic local patch over generative redrawing when the target area is flat, textured in a regular way, or carries text. Generative edits can resize the canvas, shift nearby pixels, and deform letterforms.

- Reserve generative editing for large or photographic regions that a local patch cannot reconstruct, and tell the user before switching because pixel exactness may be lost.

- Confirm the user has the right to make the edit when the request would remove attribution or a rights notice. Keep required attribution intact and offer a crop or caption alternative instead of stripping it.

## Patch only the target region

- Record the source width, height, and format before editing, and work on a copy so the original stays available for comparison.

- Locate the smallest rectangle or mask that covers the target, then inspect a zoomed crop of that region and its surroundings before changing anything.

- Fill flat areas by sampling the surrounding background color or gradient. Extend regular patterns by copying aligned clean pixels from beside the target rather than painting an approximation.

- Restore underlying text from clean instances of the same glyphs elsewhere in the image when they exist. Preserve the original punctuation, spacing, weight, and baseline, and never invent labels, dates, or wording that the source does not support.

- For a batch of similar images, finish and verify one pilot first, then reuse the recipe while checking each image separately because target position and underlying content vary.

- Save the result losslessly, such as PNG, when untouched pixels must stay identical. Lossy recompression changes pixels outside the patch even when the edit itself is local.

## Verify before delivering

- Check that the output width and height match the source exactly. Reject and redo any result that was resized, cropped, or padded.

- Diff the output against the source and confirm that changed pixels fall only inside the intended mask. Investigate any change outside it instead of explaining it away.

- View a zoomed crop of the patched region at full resolution. Look for residue, halos, broken strokes, substituted punctuation, and text that reads differently from the source.

- Compare the full image side by side with the source for shifts in layout, color, or sharpness outside the patch.

- Report honestly when a clean patch is not achievable, name the visible defect, and offer the closest alternative. Do not present a flawed redraw as an exact edit.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask for the original or a higher resolution source when the target overlaps fine detail that the supplied image cannot reconstruct.

- Suggest a crop when the unwanted element sits at an edge and the user does not need the full frame.

- Rebuild a slide or graphic from its source file when one exists, since editing the source keeps text and layout exact.
