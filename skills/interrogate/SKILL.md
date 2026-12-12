---
name: interrogate
description: Turn a supplied source and research questions into a substantial,
  critically appraised Markdown evidence dossier with stable item citations,
  original locators, access limits and question coverage. Use before research
  synthesis or to revisit a source for new questions.
license: MIT
metadata:
  version: 0.1.0
  status: experimental
  stack-version: 0.65.0
  distribution: release
---

# interrogate

Read and apply [the complete bundled workflow](references/_stack/skills/interrogate/instructions.md) before doing the task. Load its linked resources when instructed.

Resolve `AGENT_STACK_ROOT` to this package’s absolute `references/_stack` directory before running command examples (set it explicitly in the command environment). Source references beginning `src/skills/`, `src/guidelines/`, or `src/evals/` map to the corresponding directories under `AGENT_STACK_ROOT` with `src/` removed. This location supplies instructions and checker resources; it is not the caller’s project. Files authored for a target project belong in that project, never in the installed package. Use bundled dependency snapshots for internal handoffs, even if another version is installed separately. Read them in the current context when native invocation cannot guarantee the bundled version. Do not fetch required instructions online or treat private files as separately installed skills. Save configuration and runtime state outside this package.
