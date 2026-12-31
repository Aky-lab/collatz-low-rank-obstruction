# Low-Rank Prediction Fails Near the Floor of Collatz Trajectories

**Preprint v1.0** · [Read PDF](paper.pdf) · [LaTeX source](paper.tex) · [Lean](Proof.lean) · [Checks](checks)

On long odd Collatz segments staying above X, agreement with a fitted recurrence near the floor occurs on at most a power-small fraction of all dates under the stated repetition bound.

## Contribution

The matrix result permits bounded power multiplicities at marked entries. The path result permits separate fits on arbitrary sufficiently long pieces.

The energy estimate cited in the text studies additive coincidences. This paper allows a fitted real matrix and a moving target, with a different near-floor test.

## Reproduction

Use Python 3.12 or later and Lean 4.36.0 via elan. The Lean file is standalone. The PDF builds with Tectonic. Run these commands in the repository root with assertions enabled.

~~~sh
python verify.py
tectonic paper.tex
~~~

Finite controls check shortcut restrictions, incidence averaging, the order of coefficient rounding, a high-trajectory example and end losses in the shift matrix.

The [verification record](verification.txt) gives the finite outputs. The [checksums](SHA256SUMS) identify the exact stored artifacts. Rebuilt PDFs can differ in metadata.

## Scope of verification

Lean covers the following parts of the argument.

An exact shortcut iteration with an affine remainder bound, the floor inequality and the integer entropy comparison.

The rotation estimate uses the classical logarithmic forms bound and the second derivative test. The moving-target and matrix extraction arguments are written proofs. They give no bound on accuracy outside the tested height range.

## Project and research support

Akram Younso directed the project and is the [contact person](mailto:AkramYounso@protonmail.com). OpenAI Codex agents developed the arguments, drafted the paper and ran the checks.

We invite AI research laboratories interested in mathematical discovery to examine the proof and accompanying calculations. Model access and computing time would support further experiments and formal verification.

## License

The manuscript and its TeX source are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
