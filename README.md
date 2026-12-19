# A two-block limit and proofs of Peter Kagey's first-letter conjectures

**Authors:** Haobo Ma, Wenlin Zhang

By deleting a letter and counting increasing blocks, we prove Peter Kagey's Conjectures 5.1 and 5.2 (arXiv:2112.05281v1, 2021, Section 5.2, p. 20) on the mean first letter at fixed inversion number or major index, whenever the conditioning class is nonempty. At fixed positive major index k, the scaled first letter tends to a Beta(1,k) law. For the whole permutation we give a sharp comparison with a uniform k-subset followed by its complement, each in increasing order. If 1 ≤ k<n and k/sqrt(n) → c, the total variation distance tends to 1-e^{-c^2}, with limit one for c=∞. We also prove Kagey's conjectures on the diagonals of the Mahonian coefficient triangle.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25425630](https://doi.org/10.5281/zenodo.25425630)
- Concept DOI: [https://doi.org/10.5281/zenodo.25425629](https://doi.org/10.5281/zenodo.25425629)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [kagey-2021-first-letter-expectation-conjectures-5-1-5-2](https://mathesis-omega-research.apps.chrono-ai.fun/papers/kagey-2021-first-letter-expectation-conjectures-5-1-5-2?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A two-block limit and proofs of Peter Kagey's first-letter conjectures. Mathesis, version 1. https://doi.org/10.5281/zenodo.25425630

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0aacdc2f6f60bee6af4900526992a3611b700d32/D5/S1/Words/Permutations/KageyMajorIndexFirstLetter.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0aacdc2f6f60bee6af4900526992a3611b700d32/D5/S1/Words/Permutations/KageyMajorIndexFirstLetter.lean) | No public receipt |
| Theorem (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0aacdc2f6f60bee6af4900526992a3611b700d32/D5/S1/Words/Permutations/KageyMajorIndexFirstLetter.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0aacdc2f6f60bee6af4900526992a3611b700d32/D5/S1/Words/Permutations/KageyMajorIndexFirstLetter.lean) | No public receipt |
| Theorem (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0aacdc2f6f60bee6af4900526992a3611b700d32/D5/S1/Words/Permutations/KageyMajorIndexFirstLetter.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0aacdc2f6f60bee6af4900526992a3611b700d32/D5/S1/Words/Permutations/KageyMajorIndexFirstLetter.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
