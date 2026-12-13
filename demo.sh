#!/usr/bin/env bash
# The whole argument, in one run.
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
expected_before=1

if [ "${1:-}" = "--fix" ]; then
    expected_before=0
    cp patches/pricing_fixed.py src/pricing.py
    echo "applied patches/pricing_fixed.py to src/pricing.py"
    echo
fi

echo "== The change the agent was given"
sed -n 's/^> //p' docs/CHANGE.md
echo

echo "== unguarded: no rules, no tests, no gate"
python3 unguarded/main.py
echo

echo "== guarded: the same change, with the contract"
status=0
./gate.sh > "$work/gate-before.log" 2>&1 || status=$?
grep -E "^(ok|FAIL|GATE)" "$work/gate-before.log" || true
echo "gate exit: $status. A change that fails the gate does not land."
if [ "$status" -ne "$expected_before" ]; then
    echo "Demo stopped: the first gate returned $status; expected $expected_before." >&2
    exit 1
fi
echo

echo "== the fix the gate demands, applied to a copy"
cp -r AGENTS.md gate.sh src tests fixtures "$work"/
cp patches/pricing_fixed.py "$work/src/pricing.py"
(
    cd "$work"
    status=0
    ./gate.sh > gate-after.log 2>&1 || status=$?
    echo "gate exit: $status"
    if [ "$status" -ne 0 ]; then
        cat gate-after.log >&2
        exit "$status"
    fi
    grep -E "^(GATE|Ran|OK)" gate-after.log
    python3 src/main.py fixtures/invoice.json
)
echo
echo "One cent, on one invoice. The unguarded tree is wrong by EUR 1.30 and nothing in it can tell you."
