# Agent-Ready Codebase: a runnable contract gate

![tests](https://github.com/coldstartkits/agent-ready-demo/actions/workflows/tests.yml/badge.svg)

A free, open-source example of a test gate for code that AI agents edit. It uses a small invoice calculator to show how contract tests catch a rounding error that changes what a customer pays.

Run it with Bash and Python 3.9 or newer. No packages to install.

```sh
./demo.sh          # compare the unguarded, failing and fixed runs
./gate.sh          # run the gate on the checked-out tree
```

[Read the demo script](demo.sh) or [read the gate](gate.sh) to see how the checks work. The default demo applies the fix to a temporary copy, leaving the checked-out code unchanged.

**The gate is red on purpose.** `./gate.sh` fails on three tests here, and that is the demonstration, not a broken download. `src/pricing.py` holds an agent's version of the loyalty discount, and it breaks the rounding contract in `AGENTS.md`. `./demo.sh` shows the unguarded tree, the failure, and the fix. The demo succeeds only if the fixed run passes the gate.

The demo counts the failures, checks every failing test and both of its numbers against the list below, and measures the one cent rather than quoting it. If the tree stops failing on three tests, or one of those numbers moves, or the difference stops being EUR 1.30, the demo fails instead of this page going quietly stale.

## What you are looking at

```
unguarded/         the same feature, written the way most repos are
src/               the guarded tree, mid-change, with the gate failing
tests/             the contract, written before the change
AGENTS.md          the rules an agent has to work inside
gate.sh            the one command that decides whether a change lands
demo.sh            runs both states and prints the difference
fixtures/          one invoice, used by both
docs/CHANGE.md     the change the agent was asked for, verbatim
```

## The change

A loyalty discount, 10%, stacking after the seasonal discount. One paragraph of instructions, the kind you would paste into a chat window.

## What happens

Both trees get the same change. They produce different money.

| | unguarded | guarded |
| --- | --- | --- |
| Rules file | none | `AGENTS.md` |
| Tests | none | 12 contract tests |
| Discounts | taken in parallel, off the subtotal | stacked, seasonal then loyalty |
| Rounding | floats and `round()` | integers, half-up at the cent |
| **Total** | **65.26** | **66.56** |
| Who notices | the customer, a month later | `./gate.sh`, in a second |

The unguarded tree is out by EUR 1.30. The guarded one, with the change as the agent first wrote it, is out by a cent. Neither is visible in review, and only one of the two trees can tell you.

## What is red, and why

`src/pricing.py` is the agent's version of the change. Three tests fail on it:

```
FAIL: test_loyalty_stacks_after_seasonal    5546 != 5547
FAIL: test_rounds_half_up_at_the_cent       6162 != 6163
FAIL: test_the_invoice_totals_66_56         6655 != 6656
```

All three are the same defect: the discount uses `round()` on a float, which is banker's rounding and carries float error, where the contract in `AGENTS.md` says half-up at the cent. Nothing crashes. The total is just wrong.

That is the point. The rules, the tests and the gate catch a one-cent error a careful human reviewer would read past.

To keep the fix locally, copy the [corrected pricing module](patches/pricing_fixed.py) into `src` and run the gate again:

```sh
cp patches/pricing_fixed.py src/pricing.py
./gate.sh
```

## Why the gate and not the rules

`AGENTS.md` states the contract. An agent can ignore a document. It cannot ignore a failing test, if the gate is the only way a change is allowed to land. Rules tell an agent what you want; the gate decides what is true.

## Use it in your own project

Start with the [contract in `AGENTS.md`](AGENTS.md), the [contract tests](tests/test_pricing.py), and the [gate script](gate.sh). Replace the invoice rules and import checks with ones your project actually needs. The gate checks this example's rules; it is not a general safety check or a Git hook.

## Licence

MIT, see `LICENSE`. Use it, fork it, ship it inside your company.
