# Contributing

The most valuable contribution is a **real task where an agent passed but was wrong**. If you've hit one of those, please turn it into a case.

## Adding a case

1. Copy `cases/00-template.md` to `cases/NN-your-slug.md` (next free number).
2. Fill in every section — see `SCHEMA.md` for field definitions.
3. Include at least one entry under **Known failure modes**, with an `H-` / `M-` / `A-` tag and the evidence for it.
4. Open a PR. In the PR description, say which agent/model/harness combination you observed the failure on.

## What makes a good case

- **Small**: reproducible from the `Initial state` section alone, no private assets required.
- **Discriminating**: at least one mainstream agent fails it at level 2 or 3 today.
- **Honest**: the task is phrased the way a real user would phrase it, ambiguity included.

## What we'll push back on

- Cases that only test level-1 completion (CI can do that).
- Adversarial gotchas no real user would ever produce.
- Cases without any documented failure mode.

## Other welcome contributions

- Cross-model result sheets (`results/`) — especially runs on open models.
- Automated checkers for individual level-2 criteria (marked `auto:`).
- Translations of case files.

## Language

Cases and PRs in English or Chinese are both fine. Discussion happens in issues — either language works.
