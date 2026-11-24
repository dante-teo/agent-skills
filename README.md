# Agent Skills

A collection of reusable skills for AI coding agents, installable with the
[Skills CLI](https://github.com/vercel-labs/skills).

## Available skills

### `boy-scout`

Cleans up and refactors your current uncommitted changes and directly affected
code while preserving behavior. It improves structure and reliability, uses
functional patterns where they make code easier to follow or test, and favors
reuse that serves a current need. It verifies the result.

This skill runs only when you explicitly ask your agent to use it.

### `reshape`

Reworks your uncommitted changes into one coherent implementation after rounds
of implementation and patches. It reads the full pending change, recovers the
intended final behavior, and rethinks the affected design across files while
preserving accepted requirements and unrelated work.

Use `boy-scout` for focused cleanup and refactoring. Use `reshape` when the
implementation needs to be reconsidered as a whole. Both skills require explicit
invocation.

## Installation

The Skills CLI requires Node.js 18 or newer. You do not need to install the CLI
globally; run it with `pnpm dlx`.

Install `boy-scout` in the current project:

```sh
pnpm dlx skills add dante-teo/agent-skills --skill boy-scout
```

Install `reshape` in the current project:

```sh
pnpm dlx skills add dante-teo/agent-skills --skill reshape
```

The CLI will prompt you to choose which supported agent or agents should receive
the skill.

To make the skill available across all of your projects, add `--global`:

```sh
pnpm dlx skills add dante-teo/agent-skills --skill boy-scout --global
```

You can also select an agent directly. For example, to install it for Codex:

```sh
pnpm dlx skills add dante-teo/agent-skills --skill boy-scout --agent codex
```

Add `--yes` to any install command to accept the default choices without
interactive prompts.

## Usage

After making code changes, explicitly ask your coding agent to apply the skill.
For example:

```text
Use the boy-scout skill to clean up and refactor my uncommitted changes and directly affected code.
```

The skill starts from the current Git diff and can refactor direct callers and
callees when it makes the affected code easier to follow, test, or reuse. It
prefers removing more lines than it adds when the code genuinely gets simpler,
and keeps additions that deliver a concrete improvement.

To reshape the entire pending implementation:

```text
Use the reshape skill to rework all my uncommitted changes into one coherent implementation, preserving the intended final behavior.
```

In Codex, you can invoke it directly as `$reshape`. It can replace patch-heavy
structure across the affected files; it has no line-count reduction target.
It verifies the result and leaves the changes uncommitted.

## Managing the skills

Check whether installed skills have updates:

```sh
pnpm dlx skills check
```

Update installed skills:

```sh
pnpm dlx skills update
```

Remove the project-scoped installation:

```sh
pnpm dlx skills remove boy-scout
```

For a global installation, include `--global` when removing it:

```sh
pnpm dlx skills remove boy-scout --global
```

Use `reshape` in place of `boy-scout` in the global, agent-specific, and removal
examples above to manage that skill.

For all commands and supported agents, see the
[Skills CLI documentation](https://github.com/vercel-labs/skills#readme).
