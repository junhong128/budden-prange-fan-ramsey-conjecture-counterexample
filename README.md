# A 29-Vertex Coloring for Two Seven-Vertex Blades

**JunHong Ong** · Preliminary mathematical note · [GitHub](https://github.com/junhong128)

A cyclic coloring gives a Gallai–Ramsey lower bound of **30** against the prediction 29. The gap grows under iteration for odd numbers of triangle colors.

The contribution concerns the specific seven-vertex blade case of [Budden and Prange, Conjecture 4.1](https://combinatorialpress.com/article/um/Volume%20123/ramsey-theory-for-a-generalized-fan-versus-triangles.pdf#page=12). Older clique Ramsey bounds already obstruct the broad conjecture in other parameters.

[Read the argument](derivation.md) · [Verification program](check.py) · [Recorded output](check-output.txt)

## Reproduce the calculation

Run `python3 check.py` from this directory using Python 3.12 with assertions enabled. The program tests the finite examples. The general conclusions depend on the arguments in the note.

## Review status

AI agents developed the candidate and the checks. The follow-up analysis had access to the proposed argument. Independent human review and priority remain open.
