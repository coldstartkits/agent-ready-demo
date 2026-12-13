# Changelog

## v1.0.0 - 2026-12-13

First tagged release.

Fixed:

- The closing sentence of `./demo.sh` was a claim in prose: "the unguarded tree is wrong by EUR 1.30". Nothing checked it, so the day either tree's arithmetic moved the demo would have printed a number that was no longer true. The demo now reads both totals out of the two trees, computes the difference, and stops with an explanation if it is not 1.30. Verified by nudging the unguarded tree by one cent and watching it stop.

Added:

- Continuous integration that runs `./demo.sh` on Python 3.9 and 3.12. The gate in this repository is red on purpose, so the CI runs the demo rather than the gate: it proves the red-before, green-after story still holds.

Unchanged:

- The two trees, the contract tests, the gate, and the change the agent was given.
