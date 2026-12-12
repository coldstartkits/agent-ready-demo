#!/usr/bin/env bash
# The whole argument, in one run.
set -uo pipefail
cd "$(dirname "$0")"

if [ "${1:-}" = "--fix" ]; then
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
./gate.sh > gate-before.log 2>&1
status=$?
grep -E "^(ok|FAIL|GATE)" gate-before.log
echo "gate exit: $status. A change that fails the gate does not land."
echo

echo "== the fix the gate demands, applied to a copy"
work=$(mktemp -d)
cp -r AGENTS.md gate.sh src tests fixtures "$work"/
cp patches/pricing_fixed.py "$work/src/pricing.py"
( cd "$work" && ./gate.sh > gate-after.log 2>&1; echo "gate exit: $?"; grep -E "^(GATE|Ran|OK)" gate-after.log; python3 src/main.py fixtures/invoice.json )
rm -rf "$work"
echo
echo "One cent, on one invoice. The unguarded tree is wrong by EUR 1.30 and nothing in it can tell you."
rm -f gate-before.log
