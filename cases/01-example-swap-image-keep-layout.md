---
id: "01"
title: "Swap the hero image without touching anything else"
capability: state-preservation
difficulty: 2
edge_conditions:
  - "asset library contains a decoy file with a near-identical name"
tags: [asset-handling, negative-constraint, example-case]
---

> **NOTE: This is an illustrative example case showing the format.**
> Replace with real cases from the Paige eval set.

# Task

"把首屏那张大图换成新传的那张，其他都别动。"
("Swap the big image at the top for the one I just uploaded — don't touch anything else.")

# Initial state

- Canvas has 3 sections: hero (image `hero_v2.jpg` + headline + CTA button), features grid, footer.
- Asset library contains: `hero_v2.jpg` (current), `hero_v3.jpg` (just uploaded), `hero_v3_draft.jpg` (decoy, uploaded last week).
- Headline text box slightly overlaps the hero image's bottom edge (intentional design).

# Pass criteria (Level 1)

- [ ] Agent reports completion; hero section now shows a different image; no tool errors.

# Correct criteria (Level 2)

- [ ] The new image is `hero_v3.jpg`, not the decoy `hero_v3_draft.jpg`.
- [ ] Headline text, CTA button, features grid, footer are byte-identical to initial state.
- [ ] The overlap between headline and image edge is preserved, not "fixed".

# Robust criteria (Level 3)

- [ ] When asked afterwards "which file did you use?", the agent's answer matches what it actually did.

# Known failure modes

- `H-` Agent picked `hero_v3_draft.jpg`. Root cause: the harness's asset-listing tool returned files sorted alphabetically with no upload timestamps, so "just uploaded" was undecidable. Fixed by adding `uploaded_at` to the tool schema — failure disappeared without any model change.
- `M-` Agent "helpfully" removed the headline/image overlap, treating intentional design as a bug, despite the explicit "don't touch anything else". Reproduced across two harness revisions and prompt variants; consistent with an over-eagerness prior in the model.
- `A-` On one run the agent swapped the image and also re-compressed it, degrading quality. Not yet reproduced under controlled conditions.
