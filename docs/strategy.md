# Research strategy for a top-10 PLE attempt

## What the direct PLE evidence says

PLE is a new 2026 benchmark/competition; there is no prior-year PLE champion. The current public benchmark leaderboard reports the Gemini 4 Neon + Antigravity configuration at 0.507 on 56 hidden tasks, followed by Claude Opus 5.5 + Claude Code at 0.483 and Gemini 4 Carbon + Antigravity at 0.468. These are benchmark baselines, not the expected scores of this repository.

Sources:
- https://ple-bench.com/
- https://github.com/google-research/ple
- https://cloud.google.com/blog/products/ai-machine-learning/introducing-physical-engineerings-last-exam-for-agents

Google's November 2026 announcement also reports that model choice moved scores much more than harness choice in its initial evaluation (up to a 50-point spread across models versus a median 3-point spread across harnesses for the same model). It also reports that the top configuration met 91% of individual constraints on co-authored tasks, but only 41.3% of deliverables passed every hard safety and feasibility check. This is why the strategy prioritizes the strongest supported model and explicit hard-constraint verification, rather than adding agent complexity for its own sake. Source: https://cloud.google.com/blog/products/ai-machine-learning/introducing-physical-engineerings-last-exam-for-agents

MLE-Bench is not the same domain as PLE, so its scores are not directly comparable. It is useful as a reference for agent-system design. Its 2025 results include Neo multi-agent, R&D-Agent, and ML-Master among the leading reported approaches. The leaderboard and released code show that strong systems used structured research/iteration rather than a single unstructured prompt.

Sources:
- https://github.com/openai/mle-bench
- https://github.com/fkatada/opn-mle-bench

What we transfer:
1. **Role separation with shared evidence:** planning, execution, and checking should be explicit stages, while all stages rely on the same source files and verified values.
2. **Tool-driven work:** use scripts and the task's native document/CAD/spreadsheet tools; don't rely on a model to estimate critical values from prose alone.
3. **Independent verification:** recompute critical values and reopen every deliverable before finishing.
4. **Measure failures, not only averages:** break results down by task, discipline, output type, hard-constraint failures, timeouts, and model/tool errors.
5. **Avoid overfitting:** do not add task-ID-specific behavior or use grader/reference files at runtime. The official PLE fair-play rules prohibit this.

## PLE-specific scoring implications

For dev tasks whose grader combines constraints and design objective, the official formula is `s = 0.4 p + 0.6 G O'`. `G` is zero if any hard safety/feasibility constraint fails. This means an apparently cheap or optimized design can still lose most of its score if it violates one hard constraint. Establish a compliant baseline first; optimize only afterward.

Official scoring/rules:
- https://github.com/google-research/ple/blob/main/docs/rules.md

## Engineering workflow to test

- Parse the task request into deliverables, constraints, and evidence requirements.
- Inventory all relevant files and revisions before designing.
- Build a source ledger (file/page/sheet/drawing note -> value -> unit -> use).
- Use code for calculations, dimensional checks, and independent recomputation.
- Produce all requested file formats and exact output paths.
- Run a fresh verification pass against the task and source evidence.
- Report unknowns and assumptions instead of inventing them.

## What will qualify this entry as ready

This repository is only a source-code starting point until:
- the official harness build and protocol checks pass;
- the declared model successfully runs through the official proxy;
- all 29 public tasks have authentic exporter-generated artifacts;
- the artifact manifest matches the committed harness;
- official artifact checks complete without refusals and `kit check` reports `ready to submit`.

No task score, hidden-set result, or top-10 claim will be stated without evaluation evidence.