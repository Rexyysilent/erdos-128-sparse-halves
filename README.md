# Erdős #128 · Sparse halves of triangle-free graphs

**Research preprint · 16 December 2026 · Independent review pending**

[Read the proof and replay guide (PDF)](E128-022700-Proof.pdf) · [Problem statement](https://www.erdosproblems.com/128) · [SHA-256 manifest](E128-022700-SHA256.txt)

The draft proposes that every triangle-free graph on $n>0$ vertices has a set of $\lfloor n/2\rfloor$ vertices spanning at most

$$
\frac{227}{10000} n^2 = 0.022700\, n^2
$$

edges. The conjectured bound of $n^2/50 = 0.020000\,n^2$ remains open in this work. No priority claim is made.

The PDF and certificate archives are preserved byte for byte from the research checkpoint. The “private research draft” wording inside them records their original status. This public release invites independent scrutiny.

## AI assistance

This is an AI-assisted computational mathematics project prepared with OpenAI GPT-6.3 Astra. The assistant developed the argument, wrote the notes and the programs, and ran the checks. The certificate was later rerun in full, and parts of it were recalculated with separate code, using Anthropic's Claude Opus 5.6. No error was found, but the written proof has not been checked line by line, independently peer reviewed or verified in a proof assistant.

## How the argument fits together

Write $p=2e(G)/n^2$. The draft first works with fractional vertex weights of total mass $n/2$.

- **Middle densities** ($0.248 \le p \le 0.362$). Under the assumption that all fractional halves exceed the proposed bound, the proof derives tests with nonnegative expectation. The certificate combines them on nine sampled positions. The checker tests strict negativity on 1,897 hosts at 46 density knots and uses cubic Bernstein coefficients to cover all 45 intervening intervals.
- **Outer densities** ($p \le 0.248$ or $p \ge 0.362$). The final note uses maximum cuts. Both boundary points overlap the middle calculation.
- **Rounding**. Moving weight between two fractional vertices while preserving their sum gives a concave cost along that line. One endpoint therefore costs no more. Repeating leaves at most one fractional vertex, which can be rounded down.

Start with page 1 of the PDF for the reading order. Its replay guide supersedes the instructions in older supporting notes.

## Reproduce the certificate

Use a fresh checkout of the whole repository. The [Core ZIP](E128-022700-Core.zip) contains the proof, source, checker and reference values. Keep the ten numbered Data ZIPs intact alongside it. No solver or model API is needed.

The following commands use Linux, 64-bit Python 3.10 or newer, NumPy, GNU coreutils and unzip. Keep Python assertions enabled. Run from the repository root.

```sh
sha256sum -c E128-022700-SHA256.txt
python3 -m venv .venv
. .venv/bin/activate
python -m pip install numpy
unzip -q E128-022700-Core.zip
python -Bu E128-022700/replay.py --check-files
python -Bu E128-022700/replay.py
```

The manifest covers the PDF and all eleven ZIPs. The full serial run can take tens of minutes. Its expected final line is `PASS: 227/10000 certificate across all densities.` Neither `--check-files` nor `--support` performs the full calculation.

### Optional parallel replay

From the repository root with the same environment active, use a fresh extraction for the [seven-process Linux driver](parallel.py). Run both commands at the end. The parallel driver checks the middle range and the support run checks the auxiliary calculations.

```sh
unzip -q E128-022700-Core.zip -d replay
ln -s "$PWD"/E128-022700-Data-*.zip replay/E128-022700/
python -Bu replay/E128-022700/replay.py --support
python -Bu parallel.py
```

Compare with the archived [support log](support.txt) and [parallel log](parallel.txt). The order of parallel output can vary. The driver compares each interval maximum with the exact fraction in `Expected-intervals.txt` inside the Core archive.

## What needs independent review

Successful replay establishes the arithmetic performed by the supplied implementation. The mathematical argument also depends on the admissibility of the tests, their translation into coefficients, the cut estimates and the results cited in the notes. In particular, reviewers can check the transitions at both density endpoints and the least negative interval, $[0.28850,0.28975]$.

For a discrepancy, please open an issue with the page or script, the relevant density or interval, and a minimal reproduction where applicable.
