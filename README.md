# PLE-NEON-ENGINE

A research-driven harness entry for Google's Physical-Engineering's Last Exam (PLE).

## Selected configuration
- Model: `google-cloud/gemini-4-neon`
- Agent runtime: Google's Antigravity CLI (`agy`) adapter
- Base implementation: Google's official `sample_submissions/agy-gemini`, adapted for Gemini 4 Neon.
- Main design emphasis: evidence-led file inspection, explicit engineering constraints, calculation with executable tools, and independent deliverable verification.

The current PLE benchmark page lists Gemini 4 Neon with the Antigravity harness at 0.507 on the 56-task hidden set, ahead of the other listed configurations. This is a published baseline, not a prediction of this modified harness's score.

## Design rationale
PLE tasks contain mixed project folders: PDFs, spreadsheets, emails, drawings, and BIM/CAD files. The implementation retains the official MCP bridge and image-aware file tools. The agent instructions require source traceability, revision awareness, unit-aware executable calculations, hard safety/feasibility gates, and independent checking before finalization.

## Research references
- PLE benchmark and leaderboard: https://ple-bench.com/
- Official PLE repository and evaluation kit: https://github.com/google-research/ple
- Google PLE announcement: https://cloud.google.com/blog/products/ai-machine-learning/introducing-physical-engineerings-last-exam-for-agents
- MLE-Bench (historical agent competition results): https://github.com/openai/mle-bench
- MLE-Bench 2025 leaderboard snapshot and open agent implementations: https://github.com/fkatada/opn-mle-bench

## Submission status
This repository currently contains the harness source and official starter infrastructure. It is **not submission-ready** until it has been built, smoke-tested, run against the gated 29-task public dev set with the declared Google-sponsored model, and the authentic exporter-generated `artifacts/` plus `manifest.json` are committed. No scores or evaluation artifacts are fabricated.

## Validation workflow
Follow the current official PLE repository instructions:
1. Accept the gated Hugging Face dataset terms and configure a read token.
2. Install Docker, `uv`, Harbor, and Google Cloud authentication as required by the official docs.
3. Run `uv run python -m kit check <entry>`.
4. Run `uv run python eval/run.py <entry>` to generate genuine artifacts.
5. Run `uv run python -m kit artifacts <entry>`, then `uv run python -m kit check <entry>` and confirm `ready to submit`.
6. Commit the harness and exported artifacts together.

Fair-play requirements: no task-specific hard-coding, no use of grader/reference files by the agent, no external web access or APIs from task containers, and no manual editing or fabrication of artifacts. See https://github.com/google-research/ple/blob/main/docs/rules.md and https://github.com/google-research/ple/blob/main/docs/artifacts.md.

## Attribution
The harness plumbing, MCP relay, task bridge, and Antigravity adapter are adapted from Google's official PLE `agy-gemini` sample and retain their Apache-2.0 notices. The task-agent instruction block has been rewritten for evidence traceability and engineering verification.

## Verified status

| Check | Status | Evidence |
|---|---|---|
| Python syntax compilation | PASS | GitHub Actions |
| Repository contract tests | PASS | GitHub Actions |
| Official PLE `kit validate` | PASS | GitHub Actions, commit `84551030a4fe89eb2c3fa8a839f16f19ca2441af` |
| Official Docker build and model connectivity | NOT RUN | Requires full local PLE environment and model proxy |
| WebSocket smoke/cancellation tests | NOT RUN | Requires official kit runtime checks |
| 29-task dev evaluation | NOT RUN | Requires gated Hugging Face dataset access and model evaluation credentials |
| Exported artifacts and manifest | NOT GENERATED | Must come from `eval/run.py`; never fabricate |

Latest CI run: https://github.com/AafiyaaBegam/my_project/actions/runs/48242703983