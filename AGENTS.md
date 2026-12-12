# Rules for any agent working in this repository

You are changing money-handling code. Read this file before your first edit, and treat it as part of the code.

## The contract

1. Every amount is an integer number of **cents**. Never a float, never a decimal string.
2. Discounts apply in this order: seasonal first, then loyalty. Order is part of the contract, not an implementation detail.
3. Each discount rounds **half-up at the cent**. Not banker's rounding, not truncation.
4. Tax applies to the discounted subtotal **after** it has been rounded.
5. `total = discounted + tax`, exactly, in cents.
6. A line with `quantity <= 0` contributes nothing.
7. No discount can produce a negative amount.

## How to make a change

1. Write the failing test first, in `tests/`. If you cannot state the new behaviour as a test, you do not understand the change yet.
2. Change the smallest amount of code that makes that test pass.
3. Run `./gate.sh`. It must exit 0. A change that fails the gate is not finished, whatever the diff looks like.
4. Report what you changed and paste the gate output. Do not report "done" without it.

## What not to do

- Do not edit `tests/` to make a change pass. If a test is wrong, say so and stop.
- Do not add a dependency. The allowlist is `dataclasses`, `typing`, `json`, `sys`, `pathlib`, `math`.
- Do not silence a failure with a try/except, a skip, or a loosened assertion.
- Do not change the contract in this file as part of a feature change. That is a separate decision, made by a human.
