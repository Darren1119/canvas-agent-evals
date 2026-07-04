# Canvas Agent Evals

**A task-based evaluation suite for canvas-editing AI agents — because "passing" is not the same as "getting it right".**

[中文版 README](./README.zh-CN.md)

## Why this exists

Most agent demos are judged by whether the task *nominally completed*. In practice, an agent can "pass" a task while quietly doing the wrong thing: ignoring a constraint, destroying existing content, hallucinating an asset, or producing something a real user would immediately reject.

While building **Paige** (an AI canvas-editing agent), I found that a small set of carefully designed tasks — each with an explicit rubric and a catalog of known failure modes — was far more useful for iteration than any aggregate benchmark score. Iterating against this suite took Paige from **70% to 100%** on the task set, and more importantly, told me *which* failures belonged to the harness (prompting, tool design, context management) and *which* belonged to the model.

This repo open-sources that method: the task format, the scoring rubric, the failure taxonomy, and a model-agnostic runner.

## What's inside

```
cases/        One markdown file per eval case (task, inputs, rubric, known failure modes)
scripts/      Model-agnostic runner (any OpenAI-compatible API)
results/      Example result sheets
SCHEMA.md     The case file format, explained
CONTRIBUTING.md   How to add a new case
```

## The rubric: three levels, not one

Every case is scored on three levels. A case only fully "counts" at level 3.

| Level | Name | Question it answers |
|-------|------|---------------------|
| 1 | **Pass** | Did the agent claim completion without errors? |
| 2 | **Correct** | Does the output actually satisfy the user's intent and every stated constraint? |
| 3 | **Robust** | Does it survive the edge conditions attached to this case (empty state, conflicting instructions, oversized input…)? |

The gap between level 1 and level 2 is where most agent products silently lose user trust. Measuring that gap is the whole point.

## The failure taxonomy: harness bug or model limitation?

Every failed run is tagged with one of:

- `H-` **Harness-side**: fixable by better prompting, tool schema, context management, or guardrails. *Examples: wrong asset path passed to a tool; instructions truncated out of context.*
- `M-` **Model-side**: reproduces across harness fixes; a genuine capability or behavior gap. *Examples: spatial reasoning errors on overlapping layers; ignoring a negative constraint under long context.*
- `A-` **Ambiguous**: needs a cross-model run to decide.

This tagging is what makes the suite useful beyond one product: `M-` failures are exactly the signal worth sending back to model training teams, and `H-` failures are the harness team's backlog.

## Running the suite

```bash
pip install -r scripts/requirements.txt

# Works with any OpenAI-compatible endpoint (DeepSeek, Anthropic via gateway, OpenAI, local vLLM…)
export EVAL_API_BASE="https://api.deepseek.com/v1"
export EVAL_API_KEY="sk-..."
export EVAL_MODEL="deepseek-chat"

python scripts/run_eval.py --cases cases/ --out results/
```

The runner executes each case, records the transcript, and produces a result sheet for human scoring against the rubric. (Level-2/3 judgments are intentionally human-scored — see `SCHEMA.md` for why.)

## Contributing

New cases are very welcome — especially real tasks where an agent *passed but was wrong*. See [CONTRIBUTING.md](./CONTRIBUTING.md). A good case is small, reproducible, and comes with at least one documented failure mode.

## License

MIT © Xie Songlun
