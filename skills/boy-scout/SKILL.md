---
name: boy-scout
description: Clean up pending code and direct dependencies without changing behavior. Explicit requests only.
disable-model-invocation: true
---

# Boy Scout

Inspect status, staged and unstaged diffs and relevant new files together. Preserve staging and unrelated edits. Stop if empty.

Before editing, run this check for all affected deterministic, side-effect-free Python or JavaScript functions. Use the installed skill directory and small synthetic inputs. Each `--args` is one valid positional argument array. Cover both flag states. Python keywords use `--kwargs` with a JSON object. Group compatible APIs per baseline.

```sh
python3 -B "$SKILL/scripts/probe.py" module.mjs read summarize --args '[[{"key":"a"}],false]' --args '[[{"key":"a"}],true]' --record .before.json
```

The probe varies nested inputs and pairs invalid records to catch shifts in error order. For other runtimes, complex values or side effects, first capture actual outcomes with isolated native tests.

Share decisions locally while preserving implicit validation and input consumption. Repeat the command with `--check` replacing `--record` alongside focused tests and diff review. Fix mismatches or keep the original path. Never overwrite the baseline. Clean up temporary files. Report changes and gaps briefly.
