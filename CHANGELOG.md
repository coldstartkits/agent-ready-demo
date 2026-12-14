# Changelog

## v1.0.0 - 2026-12-13

First tagged release.

Fixed:

- The closing sentence of `./demo.sh` was a claim in prose: "the unguarded tree is wrong by EUR 1.30". Nothing checked it, so the day either tree's arithmetic moved the demo would have printed a number that was no longer true. The demo now reads both totals out of the two trees, computes the difference, and stops with an explanation if it is not 1.30. Verified by nudging the unguarded tree by one cent and watching it stop.

Added:

- Continuous integration that runs `./demo.sh` on Python 3.9 and 3.12. The gate in this repository is red on purpose, so the CI runs the demo rather than the gate: it proves the red-before, green-after story still holds.

Unchanged:

- The two trees, the contract tests, the gate, and the change the agent was given.

## v1.0.1 - 2026-12-13

The page GitHub serves to a stranger now states a number the demo checks.

Fixed:

- The README says the gate fails on three tests here. That was prose about a tree, and prose about a tree drifts the moment the tree changes: a fourth failing test, or a fix that makes the first gate pass, would have left the first screen wrong with nothing to notice. The demo now counts the failures in the run it just made and stops if the README does not say the same number.

- Verified both ways: changing the README to say two makes the demo stop and quote the line it wanted; applying the fix to the guarded tree makes the demo stop earlier, at the exit-code check that was already there.

- The README says the demo counts the failures and measures the one cent, so the next reader knows which numbers on the page are checked.

## v1.0.2 - 2026-12-13

The list of failing tests on the first screen is checked too.

Added:

- The README lists the three failing tests with their assertion numbers. Those are claims about a tree, and a count that still matches while the numbers underneath it have moved is still a page that lies. The demo now reads every listed failure out of the README and checks the name and both numbers against the run it just made.

- Verified by changing one number in the README: the demo stops and says which claim the run disagrees with.

- The README says which of its numbers are checked, so a reader knows the page is measured rather than remembered.
