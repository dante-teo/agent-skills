"""Compare deterministic, side-effect-free functions using synthetic JSON examples."""
import argparse
import copy
import importlib
from itertools import islice
import json
from pathlib import Path
import subprocess
import sys
import tempfile


def mutations(value):
    """Replace one node at a time, including nested fields."""
    yield None
    if isinstance(value, str):
        yield 1
        yield ""
    elif isinstance(value, bool):
        yield not value
    elif isinstance(value, (int, float)):
        yield "invalid"
        yield -1
        yield 0
    elif isinstance(value, (dict, list)):
        yield type(value)()
        for key in (value if isinstance(value, dict) else range(len(value))):
            smaller = value.copy()
            del smaller[key]
            yield smaller
            for replacement in mutations(value[key]):
                changed = value.copy()
                changed[key] = replacement
                yield changed


def conflicting_records(value):
    """Expose order changes when separate validation passes become one loop."""
    if not isinstance(value, list) or not value:
        return
    first = value[0]
    if not isinstance(first, (list, dict)):
        return
    keys = first if isinstance(first, dict) else range(len(first))
    keys = list(islice(keys, 6))
    for left in keys:
        for right in keys:
            if left == right:
                continue
            a = first.copy()
            a[left] = None
            for invalid in ("", None) if isinstance(first[right], str) else (-1, None):
                b = first.copy()
                b[right] = invalid
                yield [a, b]


def cases(args, kwargs):
    yield args, kwargs
    for container in (args, kwargs):
        for key in (container if isinstance(container, dict) else range(len(container))):
            for variants in (mutations, conflicting_records):
                for replacement in variants(container[key]):
                    changed = container.copy()
                    changed[key] = replacement
                    yield (changed, kwargs) if container is args else (args, changed)


def encode(value):
    if type(value) in (list, tuple):
        return [type(value).__name__, [encode(v) for v in value]]
    if type(value) is dict:
        return ["dict", [[encode(k), encode(v)] for k, v in value.items()]]
    if type(value) in (str, int, float, bool, type(None)):
        return value
    raise TypeError(f"Unsupported result {type(value).__name__}. Use a native test.")


def python_results(module, functions, examples):
    sys.path.insert(0, str(Path.cwd()))
    path = module.resolve()
    name = ".".join(path.relative_to(Path.cwd()).with_suffix("").parts)
    api = importlib.import_module(name)
    if Path(api.__file__).resolve() != path:
        raise ImportError(f"Expected {path}, got {api.__file__}")
    results = []
    for name in functions:
        function = getattr(api, name)
        if not callable(function):
            raise TypeError(name)
        for args, kwargs in examples:
            positional, keywords = copy.deepcopy((args, kwargs))
            try:
                value = function(*positional, **keywords)
            except Exception as error:
                kind = type(error)
                results.append(["raise", kind.__module__ + "." + kind.__qualname__, encode(error.args)])
            else:
                results.append(["return", encode(value)])
    return results


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("module", type=Path)
    cli.add_argument("functions", nargs="+")
    cli.add_argument("--args", type=json.loads, action="append", required=True,
                     help="JSON positional argument array. Repeat for more valid seeds.")
    cli.add_argument("--kwargs", type=json.loads, default={}, help="Python keyword arguments")
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--record", type=Path, help="Create a new baseline")
    mode.add_argument("--check", type=Path, help="Compare with a recorded baseline")
    args = cli.parse_args()
    if not isinstance(args.kwargs, dict) or not all(isinstance(v, list) for v in args.args):
        cli.error("Use arrays for --args and an object for --kwargs")
    if not args.module.is_file() or Path.cwd() not in args.module.resolve().parents:
        cli.error("Choose a file inside the current project")
    examples = []
    seen = set()
    for seed in args.args:
        for item in cases(seed, args.kwargs):
            key = json.dumps(item, allow_nan=False)
            if key in seen:
                continue
            seen.add(key)
            if len(examples) * len(args.functions) >= 512:
                cli.error("Too many calls. Use smaller examples.")
            examples.append(item)
    inputs = [[fn, a, kw] for fn in args.functions for a, kw in examples]
    if args.module.suffix == ".py":
        # Ignore stale bytecode even when same-sized edits occur within a second.
        with tempfile.TemporaryDirectory() as cache:
            sys.pycache_prefix = cache
            sys.dont_write_bytecode = True
            results = python_results(args.module, args.functions, examples)
    elif args.module.suffix in (".js", ".mjs", ".cjs"):
        if args.kwargs:
            cli.error("Use positional arguments for JavaScript")
        run = subprocess.run(["node", Path(__file__).with_name("probe.mjs"), args.module.resolve()],
                             input=json.dumps(inputs), text=True, capture_output=True)
        if run.returncode:
            cli.error(run.stderr)
        results = json.loads(run.stdout)
    else:
        cli.error("Use native characterization tests for this language")
    if len(inputs) != len(results):
        cli.error("Incomplete probe results")
    snapshot = json.dumps([str(args.module), inputs, results], allow_nan=False)
    if args.record:
        for i, name in enumerate(args.functions):
            if results[i * len(examples)][0] != "return":
                cli.error(f"First example failed for {name}: {results[i * len(examples)]!r}")
        with args.record.open("x", encoding="utf8") as f:
            f.write(snapshot)
    else:
        module, previous, expected = json.loads(args.check.read_text(encoding="utf8"))
        if module != str(args.module) or json.dumps(previous) != json.dumps(inputs):
            cli.error("Inputs changed. Repeat the original command with --check.")
        if len(expected) != len(results):
            cli.error("Incomplete baseline")
        changes = [(case, old, new) for case, old, new in zip(inputs, expected, results)
                   if json.dumps(old) != json.dumps(new)]
        if changes:
            for case, old, new in changes[:5]:
                print(f"{case!r}: {old!r} -> {new!r}", file=sys.stderr)
            sys.exit(f"{len(changes)} changed outcomes")
    print(f"{len(inputs)} calls, {sum(r[0] == 'raise' for r in results)} exceptions",
          "recorded" if args.record else "matched")


if __name__ == "__main__":
    main()
