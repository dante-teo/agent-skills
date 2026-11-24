---
name: boy-scout
description: Improve current uncommitted code and directly affected code through focused cleanup and refactoring while preserving intended behavior. Use when explicitly asked to apply Boy Scout.
disable-model-invocation: true
---

# Boy Scout

Prioritize clear structure, reliable behavior, and reuse or flexibility that serves a current need. Prefer removing more lines than you add when that genuinely simplifies the code. Judge the result against the actual callers, code paths, and supported edge cases. Keep added lines when they deliver a concrete improvement.

## Scope

Start from current staged, unstaged, and relevant untracked changes (or task-changed files when Git is unavailable). Follow the affected behavior into direct callers, callees, tests, and documentation. Edit those parts when needed for a coherent refactor, even if they fall outside the original diff. Preserve unrelated user work. If there are no changes, report that there is no target.

## Improve the affected code

- Restructure awkward responsibilities, data flow, or error handling when a focused change makes the affected path clearer or more reliable. Remove dead code, redundant branches, and wrappers that no longer serve a purpose.
- Apply functional principles where they make the code clearer or easier to test. Prefer pure functions for calculations and rules, explicit inputs and outputs, and immutable data where practical. Keep I/O and state changes at clear boundaries. Use plain loops and local mutation when they better fit the code.
- Reuse existing logic where it fits. Share a rule when current callers need the same behavior, and use simple composition or explicit parameters to support real differences between them. Avoid speculative helpers, extension points, configuration, and layers.
- Preserve observable behavior, public contracts, and supported edge cases. Keep the work local to the affected behavior. Leave feature additions, behavior changes, and broader redesigns out of this pass.
- Use existing tests to protect affected behavior. Add focused coverage for a concrete regression risk when needed. Choose a smaller refactor if the larger one needs disproportionate scaffolding to verify.
- Make the worthwhile improvements and stop when the remaining code reads clearly and handles its current needs. Leaving the code as-is is a valid outcome.

## Verify

Run relevant tests or checks and inspect the final diff for behavior changes and unrelated churn. Briefly report what improved, what you verified, and any verification gaps.
