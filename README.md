# Agent Skills

English · [简体中文](README.zh-CN.md)

| Skill | When to use it |
| --- | --- |
| [Boy Scout](skills/boy-scout/SKILL.md) | Clean up a pending change and its direct dependencies while preserving observable behavior, including errors. |
| [Reshape](skills/reshape/SKILL.md) | Turn a series of patches into one coherent implementation across files, guided by the latest requirements. |
| [Blender Production](skills/blender-production/SKILL.md) | Build, refine or critique editable Blender scenes and animations using rendered comparisons. |

Both coding skills require explicit invocation. Choose Boy Scout when the design works and needs local cleanup. Choose Reshape when the design itself needs another pass.

## Install

Use pnpm with a compatible Node.js release. The [Skills CLI](https://github.com/vercel-labs/skills) version tested here, 1.5.22, requires Node.js 22.20.0 or newer.

From the project where you want to use the skills, install all three for Codex.

```sh
pnpm dlx skills add dante-teo/agent-skills --agent codex --skill boy-scout reshape blender-production
```

For one skill, keep just its name after `--skill`. Omit `--agent codex` to choose another agent. Add `--global` to install across projects or `--yes` to skip prompts.

To try unpublished changes, replace the GitHub source with the path to your local checkout.

```sh
pnpm dlx skills add /path/to/agent-skills --agent codex --skill boy-scout
```

Each installation includes the selected skill's instructions, agent metadata and any runtime helpers or reference guides it uses. Repository tests, evaluation fixtures and CI files stay outside the skill packages.

## Use in Codex

### Boy Scout

```text
Use $boy-scout to clean up my uncommitted changes. Preserve the public API
and error behavior. Show me what you verified.
```

The [behavior probe](skills/boy-scout/scripts/probe.py) uses Python 3. JavaScript modules also need Node.js. The agent runs the same examples before and after editing, comparing return values and exceptions. It varies nested inputs and pairs invalid records to check which error occurs first.

- Use small synthetic examples. The probe imports the module and calls functions repeatedly. Its temporary JSON file contains inputs, outputs and error details.
- Use the probe only for deterministic functions that are safe to repeat. For code that writes files, calls services, uses complex objects or runs in other languages, use the project's own tests with isolated dependencies.
- A match covers the sampled calls. Keep existing tests for behavior outside those examples. If a comparison fails, inspect the difference before accepting the refactor.

### Reshape

```text
Use $reshape to consolidate the pending changes across the API and UI.
The latest requirement is that an empty selection clears the filter.
Keep the existing API and leave unrelated edits alone.
```

Tell the agent which decisions supersede earlier patches. Reshape reviews staged, unstaged and relevant new files, updates affected tests and documentation, and leaves the result uncommitted.

### Blender Production

Make sure `blender --version` works or give the agent the executable path. The helper runs inside Blender using its bundled Python. The agent needs image access to review the renders.

```text
Use $blender-production to make a tiny celadon espresso cup with a gold
rim and heart latte art. Check the handle from above and show a polished
three-quarter view. Use one process, two CPU threads and 384 px previews.
Stop before a full-resolution render.
```

For an existing scene, specify what to preserve and where to save the revision.

```text
Use $blender-production to improve the lighting in studio.blend. Keep the
camera and materials fixed. Show the same frame before and after, and
save the revision as a separate file.
```

For animation, share the intended focal point, approved references and any timing constraints. Keep recurring client preferences in the project’s style guide. For feedback without edits, request a critique and supply a playable preview with sound when available.

```text
Use $blender-production to critique teaser.mp4 without editing it.
The room should feel busy, but the exhibition date must be easy to read.
Within six seconds, where could we give the date more time? Check the
sound cues against the action and point to specific moments.
```

The skill uses different checks as the work progresses.

- **Before detailing**, [art direction](skills/blender-production/references/art-direction.md) tests what draws the eye and whether simplifying a competing element helps. [Environmental construction](skills/blender-production/references/environmental-construction.md) checks supports and clearances from another angle. For [hair, fur and fibers](skills/blender-production/references/fibers.md), trace growth and coverage before adding strands.
- **During refinement**, [lighting and materials](skills/blender-production/references/lighting-and-materials.md) compares visible lights with their effect on nearby surfaces. [Cinematography](skills/blender-production/references/cinematography.md) covers camera moves, pacing, sound and the final hold.
- **Before handoff**, the [art-director review](skills/blender-production/references/final-review.md) ranks up to three visible issues by impact. For authorized edits, the agent corrects clear problems and compares renders again. For critique, it reports findings and suggested tests.

The [preview launcher](skills/blender-production/scripts/preview) uses a POSIX shell and Blender on PATH. Each run needs a new output directory. See [production and rendering](skills/blender-production/references/production.md) for direct invocation, preview limits, render benchmarks and project cleanup, or [visual diagnosis](skills/blender-production/references/visual.md) for troubleshooting.

Adapted from [数字生命卡兹克’s Yuanmingyuan workflow](https://x.com/Khazix0918/status/2133770464149623120).

## Manage installations

List project skills, update one, or remove it. Substitute any installed skill name. For a global installation, use `--global` in place of `--project` on update and add `--global` to list or remove.

```sh
pnpm dlx skills list
pnpm dlx skills update boy-scout --project
pnpm dlx skills remove boy-scout
```

## For contributors

Run the suite from the repository root with Python 3, PyYAML, Node.js and Blender available.

```sh
python3 -B -m unittest discover -s tests -v
```

Keep development fixtures in `tests/` or `eval/`. The [package checks](tests/test_skills.py) reject unexpected files and symlinks under `skills/`. Update the allowlist when intentionally shipping a new runtime file.
