#!/usr/bin/env python3
"""Model-agnostic eval runner.

Executes each case in `cases/` against any OpenAI-compatible chat API,
records full transcripts, and emits a result sheet (markdown) for human
scoring at levels 2 and 3.

Level 1 (nominal pass) is recorded automatically from the run outcome.
Levels 2/3 are intentionally left to a human scorer — see SCHEMA.md.

Usage:
    export EVAL_API_BASE="https://api.deepseek.com/v1"
    export EVAL_API_KEY="sk-..."
    export EVAL_MODEL="deepseek-chat"
    python scripts/run_eval.py --cases cases/ --out results/
"""

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

FRONT_MATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def parse_case(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = FRONT_MATTER_RE.match(text)
    if not m:
        raise ValueError(f"{path}: missing YAML front matter")
    # Minimal front-matter parsing (avoids a YAML dependency).
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.lstrip().startswith("-"):
            key, _, val = line.partition(":")
            meta[key.strip()] = val.strip().strip('"')
    body = text[m.end():]

    def section(name: str) -> str:
        sec = re.search(rf"^# {name}\n(.*?)(?=^# |\Z)", body, re.DOTALL | re.MULTILINE)
        return sec.group(1).strip() if sec else ""

    return {
        "id": meta.get("id", path.stem),
        "title": meta.get("title", path.stem),
        "file": path.name,
        "task": section("Task"),
        "initial_state": section("Initial state"),
    }


def call_model(api_base: str, api_key: str, model: str, messages: list) -> dict:
    req = urllib.request.Request(
        url=f"{api_base.rstrip('/')}/chat/completions",
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        data=json.dumps({"model": model, "messages": messages}).encode("utf-8"),
    )
    with urllib.request.urlopen(req, timeout=300) as resp:
        return json.loads(resp.read().decode("utf-8"))


SYSTEM_PROMPT = (
    "You are a canvas-editing agent. You will be given the initial state of a "
    "workspace and a user task. Describe, step by step, exactly what actions "
    "you would take (which tools you would call, with which arguments) and "
    "the final state of the canvas. Be concrete and complete."
)


def run_case(case: dict, api_base: str, api_key: str, model: str) -> dict:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": f"## Initial state\n{case['initial_state']}\n\n## Task\n{case['task']}",
        },
    ]
    record = {"case": case, "model": model, "messages": messages}
    try:
        resp = call_model(api_base, api_key, model, messages)
        record["response"] = resp["choices"][0]["message"]["content"]
        record["level1_pass"] = True  # nominal completion; refine per-harness
        record["error"] = None
    except Exception as exc:  # noqa: BLE001
        record["response"] = None
        record["level1_pass"] = False
        record["error"] = str(exc)
    return record


def write_sheet(records: list, out_dir: Path, model: str) -> Path:
    stamp = dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    sheet = out_dir / f"result-{model.replace('/', '_')}-{stamp}.md"
    lines = [
        f"# Eval run — `{model}` — {stamp}",
        "",
        "| Case | L1 Pass (auto) | L2 Correct (human) | L3 Robust (human) | Failure tag(s) | Notes |",
        "|------|----------------|--------------------|-------------------|----------------|-------|",
    ]
    for r in records:
        c = r["case"]
        l1 = "✅" if r["level1_pass"] else f"❌ ({r['error']})"
        lines.append(f"| {c['id']} {c['title']} | {l1} |  |  |  |  |")
    lines += ["", "## Transcripts", ""]
    for r in records:
        lines.append(f"### Case {r['case']['id']} — {r['case']['title']}")
        lines.append("```")
        lines.append(r["response"] or f"[run failed: {r['error']}]")
        lines.append("```")
        lines.append("")
    sheet.write_text("\n".join(lines), encoding="utf-8")
    return sheet


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", default="cases/")
    ap.add_argument("--out", default="results/")
    args = ap.parse_args()

    api_base = os.environ.get("EVAL_API_BASE")
    api_key = os.environ.get("EVAL_API_KEY")
    model = os.environ.get("EVAL_MODEL")
    if not all([api_base, api_key, model]):
        print("Set EVAL_API_BASE, EVAL_API_KEY, EVAL_MODEL", file=sys.stderr)
        return 1

    case_files = sorted(
        p for p in Path(args.cases).glob("*.md") if not p.stem.startswith("00-")
    )
    if not case_files:
        print("No case files found.", file=sys.stderr)
        return 1

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    records = []
    for path in case_files:
        case = parse_case(path)
        print(f"Running case {case['id']}: {case['title']} …")
        records.append(run_case(case, api_base, api_key, model))

    sheet = write_sheet(records, out_dir, model)
    print(f"\nResult sheet written to {sheet}")
    print("Now score levels 2 and 3 by hand against each case's criteria.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
