# Case File Format

Each case lives in `cases/` as a single markdown file with YAML front matter. File name convention: `NN-short-slug.md` (e.g. `01-swap-hero-image.md`).

## Front matter fields

```yaml
id: "01"                  # stable ID, never reused
title: "Swap hero image without touching layout"
capability: constraint-following   # one primary capability under test
difficulty: 2             # 1 = basic, 2 = realistic, 3 = adversarial
edge_conditions:          # what makes level-3 scoring possible
  - "target asset name is similar to a decoy asset"
tags: [asset-handling, negative-constraint]
```

`capability` should be one of (extend via PR if needed):
`instruction-following` · `constraint-following` · `asset-handling` · `spatial-layout` · `state-preservation` · `ambiguity-resolution` · `recovery-from-error` · `refusal-when-appropriate`

## Body sections (all required)

### Task
The user request, written exactly as a real user would phrase it — including any vagueness that is part of the test. Do not "clean up" the phrasing; ambiguity is often the point.

### Initial state
What exists on the canvas / in the workspace before the agent starts. Keep it minimal but complete enough to reproduce.

### Pass criteria (Level 1)
What the agent must nominally deliver, with no errors thrown.

### Correct criteria (Level 2)
The full list of user intents and constraints that must hold. Each item should be independently checkable with a yes/no answer.

### Robust criteria (Level 3)
How the case behaves under its `edge_conditions`. Usually 1–2 checks.

### Known failure modes
Observed failures, each tagged `H-` / `M-` / `A-` and described in one or two sentences: what happened, and the evidence for the tag. This section is the most valuable part of a case — a case with zero documented failures probably isn't testing anything interesting.

## Why level 2/3 are human-scored

Level-1 pass/fail can be automated. Levels 2 and 3 are deliberately human-judged because (a) "satisfies user intent" is exactly the kind of judgment that current LLM-as-judge setups are systematically over-lenient on, and (b) the act of scoring is where product taste gets built. Automating it would optimize away the point.

If you contribute an automated checker for a specific criterion, mark it `auto:` in the criteria list — partial automation is welcome as long as the final call stays human.
