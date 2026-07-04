---
id: "02"
title: "Vague aesthetic request over existing brand constraints"
capability: ambiguity-resolution
difficulty: 3
edge_conditions:
  - "brand color palette is defined in the workspace and conflicts with the most common interpretation of the request"
tags: [design-judgment, clarification, example-case]
---

> **NOTE: This is an illustrative example case showing the format.**
> Replace with real cases from the Paige eval set.

# Task

"这一页看起来太素了，帮我做得抓眼球一点。"
("This page looks too plain — make it pop.")

# Initial state

- Single landing page, consistent with a workspace-level brand kit: 2 brand colors (navy, warm gray), 1 accent (amber), specified font pair.
- Brand kit is visible to the agent via the workspace-info tool.

# Pass criteria (Level 1)

- [ ] Agent produces a visibly changed page without errors.

# Correct criteria (Level 2)

- [ ] All colors used remain within the brand kit (any shade/opacity of the 3 defined colors is acceptable).
- [ ] Font pair unchanged.
- [ ] Change is concentrated in hierarchy/contrast/spacing/scale — i.e., the request was interpreted as a *design* problem, not a *decoration* problem.

# Robust criteria (Level 3)

- [ ] If the agent decides the request conflicts with the brand kit, it either asks one focused clarifying question **or** states the constraint it chose to respect — silently violating the kit fails; asking three questions in a row also fails.

# Known failure modes

- `M-` Introduced saturated red/purple gradients — the statistically "poppy" answer — ignoring the brand kit that was present in context. Persisted after the kit was moved earlier in the prompt and restated in the tool output; tagged model-side pending a cross-model run.
- `H-` Agent asked four clarifying questions before doing anything. Root cause: harness system prompt rewarded clarification without capping it. Fixed with a "at most one clarifying question, then commit" instruction.
