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

### `blender-production`

Builds and refines editable Blender models, scenes and animations. The agent
compares rendered views against the brief, fixes visible problems and checks
the saved project. The included Python helper runs inside Blender.

See the [workflow](skills/blender-production/SKILL.md), [visual troubleshooting
guide](skills/blender-production/references/visual.md) and [preview and render
settings](skills/blender-production/references/production.md).

Adapted from [数字生命卡兹克’s Yuanmingyuan workflow](https://x.com/Khazix0918/status/2133770464149623120).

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

From your artwork project, install `blender-production` for Codex from GitHub
once the skill is published.

```sh
pnpm dlx skills add dante-teo/agent-skills --skill blender-production --agent codex
```

To try unpublished changes, run this command from the root of this checkout.
Add `--global` to use the local skill in other projects.

```sh
pnpm dlx skills add . --skill blender-production --agent codex
```

If you omit `--agent`, the CLI prompts you to choose which agents should
receive the skill.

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

### Blender production

Open the artwork project in Codex. Check that `blender --version` works or
give Codex the executable path. The helper uses Blender’s bundled Python.
The agent needs to be able to open images to judge the renders.

For a lightweight test, try this prompt.

```text
Use $blender-production to make a tiny celadon espresso cup with a gold
rim and heart latte art. Check the handle from above and show me a polished
three-quarter view. Use one Blender process, two CPU threads and 384 px
previews. Stop before a full-resolution render.
```

For an existing scene, name the file, the visible problem and what to preserve.

```text
Use $blender-production to improve the lighting in studio.blend. Keep the
camera and materials fixed. Show the same frame before and after, and
save the revision as a separate file.
```

### Code cleanup and refactoring

After making code changes, explicitly ask for `boy-scout`.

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

Use `reshape` or `blender-production` in place of `boy-scout` in the global,
agent-specific, and removal examples above.

For all commands and supported agents, see the
[Skills CLI documentation](https://github.com/vercel-labs/skills#readme).
