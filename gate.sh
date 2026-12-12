#!/usr/bin/env bash
# The gate. Exit 0 means a change may land. Nothing else means anything.
set -uo pipefail
cd "$(dirname "$0")"
fail=0

echo "== rules file"
if [ -f AGENTS.md ]; then echo "ok   AGENTS.md present"; else echo "FAIL AGENTS.md missing"; fail=1; fi

echo "== syntax"
if python3 -m compileall -q src tests > /dev/null 2>&1; then echo "ok   compiles"; else echo "FAIL does not compile"; fail=1; fi

echo "== dependencies"
python3 - <<'PY' || fail=1
import ast, pathlib, sys
allow = {"dataclasses", "typing", "json", "sys", "os", "pathlib", "math"}
allow |= {p.stem for p in pathlib.Path("src").glob("*.py")}
bad = []
for path in sorted(pathlib.Path("src").rglob("*.py")):
    for node in ast.walk(ast.parse(path.read_text())):
        if isinstance(node, ast.Import):
            bad += [f"{path}: {a.name}" for a in node.names if a.name.split(".")[0] not in allow]
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] not in allow:
                bad.append(f"{path}: {node.module}")
if bad:
    print("FAIL imports outside the allowlist: " + ", ".join(bad))
    sys.exit(1)
print("ok   stdlib only")
PY

echo "== contract tests"
if python3 - <<'PYTESTS' 2>&1 | tail -n 60; then
import sys
import unittest

suite = unittest.defaultTestLoader.discover("tests")
result = unittest.TextTestRunner().run(suite)
if not result.testsRun:
    print("FAIL no contract tests discovered", file=sys.stderr)
    sys.exit(1)
if len(result.skipped) == result.testsRun:
    print("FAIL all contract tests skipped", file=sys.stderr)
    sys.exit(1)
sys.exit(0 if result.wasSuccessful() else 1)
PYTESTS
    echo "ok   tests"
else
    echo "FAIL tests"
    fail=1
fi

if [ "$fail" -eq 0 ]; then
    echo "GATE pass"
else
    echo "GATE fail"
    echo "This repository ships mid-change on purpose: see What is red, and why, in README.md."
fi
exit "$fail"
