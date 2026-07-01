# Reference Software Delivery — record

**Cohort 3, the one sanctioned final Spark-centric initiative.** Purpose: prove Spark's *software*
production line can run end-to-end. Output is deliberately tiny; the traversal is the point.

**Result: YES — the software line ran end-to-end.** Every station exercised once; every gap found honestly.

## The stations (all traversed)

| # | Station | How it ran | Honest gap found → classification |
|---|---------|-----------|-----------------------------------|
| 1 | Planning | Spark inference → `PLAN.md` | `plan.create` MCP not CLI-drivable → **COMPLETE** (wire a planning entrypoint) |
| 2 | Repository | Spark **Execution Engine** (`GhExecutor`) created the real repo | `repo.create` MCP passes `None` → **COMPLETE** (E024) |
| 3 | Code generation | Spark inference generated module + tests | `codegen` MCP stubbed → **COMPLETE** (E024); **and quality gap → BUILD (E008, below)** |
| 3b | Revise loop | inference regenerated from test failures | converged in **2 cycles** (content needed 1); regressed the CLI once |
| 4 | Testing | `pytest` — 1 test, green | works; caught the broken first-pass code |
| 5 | Deployment | `git push` + `gh release v0.1.0` (real artifact, not Pages) | works via the proven `gh` delegate |
| 6 | Evidence | this file + repo + release URLs | works |
| 7 | Retrospective | below | — |

**Primary evidence:** repo `https://github.com/rhyscraig/spark-ref-slugify` · release
`.../releases/tag/v0.1.0` · `pytest` green · `python -m slugify "Hello, World!"` → `hello-world`.

## The binding finding (the expensive uncertainty this run removed)

**The weak station on the software line is code generation, not the plumbing.** The local model
(mistral) produced *plausible-but-wrong* code twice: first the wrong algorithm (stripped separators
before converting them), then — while fixing that — it **regressed the CLI**. It self-corrected over
two revise cycles but needed a senior correction to finish. Contrast the content line: one revise
cycle shipped. So:

- Planning / repo / codegen-wiring / orchestration are **COMPLETE** gaps (finish existing stations).
- **Code-generation *quality* is a BUILD gap → it pulls E008 (a stronger cloud code model)** — and
  now that pull is justified by *real production demand*, not aspiration: *a software product could
  not honestly traverse the codegen station on the local model alone.*

## Scorecards

- **Two-question (Constitution 19):** Product ✓ (a real, released utility) · Org ✓ (the software line
  is now proven; the factory manufactures **both** content and software).
- **Uncertainty eliminated:** *Can Spark's software line run end-to-end?* → **Yes** (permanent).
- **What became simpler:** the remaining Spark backlog collapsed from "significant" to **one named
  demand-justified item (E008)** plus a few COMPLETE-the-wiring tasks. The factory is now operational
  in the full sense — future Spark work must be pulled by real external products.
