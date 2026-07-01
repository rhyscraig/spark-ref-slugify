# Reference Software Delivery — BRIEF

**Purpose:** the first end-to-end run of Spark's *software* production line (Cohort 3). The output is
deliberately tiny; the point is to exercise every station once and discover every gap honestly.

## Idea

`slugify` — a Python library + CLI that converts an arbitrary string into a URL-safe slug.

- `slugify("Hello, World!")` → `"hello-world"`
- Lowercases; spaces/underscores → single hyphen; strips punctuation; collapses repeats; trims
  leading/trailing hyphens; empty/whitespace-only → `""`.
- CLI: `python -m slugify "Some Title"` prints the slug.

## Definition of done (every station exercised once)

Idea → Planning → Repository → Code generation → Testing → Deployment → Evidence → Retrospective.
Deployment for software = a real GitHub repo + a tagged release (not Pages). Tests must pass.
