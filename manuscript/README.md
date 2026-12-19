# First letters at fixed inversion number or major index

Build `note.tex` using Tectonic 0.17.0 (`tectonic note.tex`), or run
`pdflatex note.tex` twice with a standard TeX Live installation. The bibliography
is in `note.tex`; neither build requires BibTeX.

Run `python3 -B verify.py` for the finite comparisons in `checks.txt`. The script
compares the inversion numerator and major-index tail formula with direct
permutation enumeration for lengths through eight, and checks the four
displayed polynomial pairs at enough integer arguments to determine the
polynomials of their stated degrees.

The two Lean declarations linked in the note prove the inversion quotient
and the monic rational-polynomial quotient at fixed major index, respectively.
Written proofs give the integral normalization, threshold counts, four explicit
polynomial pairs, inversion first-letter distribution and asymptotics, beta
limit, the sharp two-block limit, and Mahonian coefficient diagonals. The finite
comparisons also cover the inversion joint counts, singleton descent sets, shifted descent sets, total variation distances, and
the four coefficient-diagonal formulas. The diagonal checks determine the
polynomials by their degree bounds.

The note is licensed under CC BY 4.0.

