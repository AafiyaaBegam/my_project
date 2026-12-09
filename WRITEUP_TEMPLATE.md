# Competition write-up template (complete only after real evaluation)

**Target:** top-10 placement. **Word limit:** 2,000 words (confirm against the active Kaggle rules before submission).

Do not submit this template as a finished write-up. Replace every bracketed placeholder only with measured evidence from the final committed harness and official evaluation outputs.

## 1. Executive summary

[Describe the harness, selected model, key technical contribution, and measured result. State the exact commit SHA.]

## 2. Harness architecture and engineering insight

[Explain the task lifecycle, task-file inventory, multimodal/MCP handling, evidence ledger, calculation strategy, verification process, deadline management, retries, and cancellation behavior. Include an architecture diagram generated from the actual implementation.]

## 3. Development-set evaluation

[Report the 29-task dev score and exact evaluator version, model ID, harness commit, and date. Include a per-task result table.]

### Required figure: score versus cost

[Plot per-task or per-discipline score against measured token/cost/time data. Explain the aggregation method and missing measurements. Do not estimate cost from tokens unless the pricing basis is documented.]

### Required figure: failure breakdown

[Break down real failures: hard safety/feasibility gate, missing or wrong deliverable, calculation error, source/revision error, MCP/tool failure, timeout, model/API error, and other. Count categories consistently and show denominator.]

## 4. Engineering reasoning and safety

[Show one representative example with source traceability, explicit units, independent calculations, hard-constraint handling, and a before/after verification result. Do not expose hidden-task information.]

## 5. Cross-model generalizability

[If required by the Kaggle rubric, run the same harness design on a second eligible Google-sponsored model using the permitted process. Report the second model, exact commit/configuration, task coverage, scores, and failure differences. Clearly distinguish diagnostic runs from the final submitted model's artifacts.]

## 6. Efficiency and scaling

[Report measured latency, tokens, model calls, tool calls, timeouts, and resource limits. Explain why the harness remains reliable across tasks of up to six hours.]

## 7. Limitations and failure analysis

[Discuss where the agent still fails, assumptions, uncertainty, discipline-specific weaknesses, and what would be improved next. Do not hide low-scoring tasks.]

## 8. Reproducibility

- Repository: https://github.com/AafiyaaBegam/my_project
- Final commit SHA: [40-character SHA]
- Model API: [exact google-cloud model ID]
- Official `kit check`: [result and logs]
- Official dev-set evaluation: [score and run ID]
- `kit artifacts`: [result]
- Artifact manifest: [verified digest]

## Required final figures

1. Harness architecture diagram.
2. Score-versus-cost plot.
3. Failure breakdown across the 29 public tasks.

All figures must be generated from actual run outputs, not illustrative or fabricated data.