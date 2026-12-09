# PLE Harness Build Instructions

This file distills the official coding-agent guide for this repository. The full, authoritative guide is maintained at https://ple-bench.com/agents.md. Before changing the harness, read that guide and the official repository's current `docs/rules.md`, `docs/artifacts.md`, `docs/models.md`, and `kit/README.md`.

## Current entry
- Entry name: `ple-neon-engine`
- Model: `google-cloud/gemini-4-neon`
- Runtime: official PLE Antigravity (`agy`) starter adapter
- Main harness: `serve.py`

## Model-list compatibility note
The hosted guide at `ple-bench.com/agents.md` currently shows an older eight-model table. The current official PLE repository's `docs/models.md` and `kit/models.py` enumerate eleven Google Cloud models, including `gemini-4-neon`, `gemini-4-carbon`, and `gemini-4-hydrogen`. The harness uses `gemini-4-neon` because it is explicitly present in the current official kit model allowlist and the public PLE leaderboard. If the organizers update the competition allowlist, follow the kit version pinned for the actual submission.

## Non-negotiable requirements
1. Keep `submission.yaml`, `serve.py`, dependencies, and all required source files at the repository root or referenced paths.
2. The harness must start a WebSocket server on `0.0.0.0:$PORT` within 120 seconds.
3. Interact with task files only through the competition protocol and task-provided MCP servers.
4. The task container has no internet. The serve container may reach only the declared model endpoint. Do not add web search, external APIs, or alternate model calls.
5. Never log, save, publish, or retain hidden task content.
6. Do not hard-code task IDs or answers, read grader/reference files at runtime, or edit generated artifacts by hand.
7. Keep dependencies pinned and never commit credentials or API keys.

## Required evaluation sequence
1. Run `python -m kit check <entry>` and fix every failure.
2. Run `eval/run.py <entry>` against the full 29-task public dev set to generate authentic `artifacts/` and `manifest.json`.
3. Run `python -m kit artifacts <entry>` and offline artifact grading.
4. Re-run `python -m kit check <entry>` after artifacts are committed; require `ready to submit`.
5. Commit harness and artifacts together. Any harness change after evaluation requires a fresh dev-set run.

## Quality objective
Optimize the actual deliverables, not just final-message fluency. Track task-level scores and failures by discipline, hard safety/feasibility gates, file format, tool/MCP errors, timeouts, and model errors. Establish a compliant baseline before cost optimization. Reopen and verify every deliverable. State assumptions and unresolved data gaps explicitly.

## Honest status reporting
Static CI is not a substitute for the official PLE build, model connectivity, protocol smoke/cancellation checks, or 29-task evaluation. Do not claim submission readiness, dev scores, hidden scores, or top-10 placement until the corresponding official evidence exists.