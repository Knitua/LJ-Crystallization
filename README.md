# Single-crystal selection and the Wulff shape for the planar Lennard–Jones potential

Jiangjie Qiu, Yijun Li, Wentao Li and Honghao Chen

This repository accompanies a candidate computer-assisted proof for free ground states of the untruncated planar 12–6 Lennard–Jones potential at zero temperature. The manuscript studies the surface-order energy, the selection of a common crystal orientation and the limiting Wulff shape.

[Read the manuscript (PDF)](Planar_LJ.pdf) · [LaTeX source](main.tex) · [Verification code at the cited revision](https://github.com/Knitua/LJ-Crystallization/tree/e01602b45c5613d33670c6629b4d46332fa258d4)

## Code availability

The [verification programs and interval certificates](anc/) are distributed with [reproduction instructions](anc/README.txt) and [SHA-256 checksums](anc/SHA256SUMS.txt). The programs verify finite inequalities. The interpolation argument, energy localization, geometric comparison and passage to the limit require mathematical review.

| Part of the manuscript | Files | What they check |
| --- | --- | --- |
| Appendix A | [shifted.py](anc/shifted.py), [224-bit record](anc/shifted224.json), [320-bit record](anc/shifted320.json) | Interpolation bounds, contact intervals and tail estimates |
| Appendix B | [packing_check.py](anc/packing_check.py) | A local packing estimate at a closest pair |
| Appendix C | [flux.py](anc/flux.py) | The triangle circulation inequality |
| Sections 5–6 and Appendix E | [bounds.py](anc/bounds.py), [audit.py](anc/audit.py) | Surface estimates, geometric constants and certificate coverage |
| Second implementation | [lj_check.js](anc/lj_check.js) | Integer and fixed-point checks of the principal numerical bounds |

## Reproduce the checks

The commands below use a POSIX shell, Python 3.12 and Node.js. The reference run used Python 3.12.16, python-flint 0.9.0, NumPy 1.26.4 and Node.js 24.22.3. Keep Python assertions enabled throughout.

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
cd anc
shasum -a 256 -c SHA256SUMS.txt
python audit.py shifted224.json shifted320.json
python bounds.py
```

On systems with GNU Coreutils, `sha256sum -c SHA256SUMS.txt` also checks the file digests. The audit checks recorded intervals and selected margins. For a complete run, regenerate the records and execute the other checks in the same directory.

```sh
python shifted.py --bits 224 --out rerun224.json
python shifted.py --bits 320 --out rerun320.json
python audit.py rerun224.json rerun320.json
cmp shifted224.json rerun224.json
cmp shifted320.json rerun320.json
python packing_check.py
python flux.py
node lj_check.js
```

The reference run reproduced both JSON files byte for byte. The packing upper bound was below 3.18. The three-variable triangle check terminated with 11,723 boxes, including boxes excluded by ordering or the triangle constraints. The net orientation cost bound was at least 1/50.

## Build the manuscript

From the repository root, run XeLaTeX twice to resolve the table of contents and references.

```sh
xelatex -no-shell-escape -halt-on-error -jobname=Planar_LJ main.tex
xelatex -no-shell-escape -halt-on-error -jobname=Planar_LJ main.tex
```

The bibliography is included in `main.tex`. Typesetting and computational verification run separately.
