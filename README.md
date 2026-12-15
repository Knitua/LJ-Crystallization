# Single-crystal selection and the Wulff shape for the planar Lennard–Jones potential

Jiangjie Qiu, Yijun Li, Wentao Li and Honghao Chen<br>
Department of Chemical Engineering, Tsinghua University, Beijing, China

[Read the manuscript (PDF)](Planar_LJ.pdf) · [LaTeX source](main.tex) · [Verification log](verification-log.txt)

The manuscript presents a candidate computer-assisted proof for free ground states of the untruncated planar 12–6 Lennard–Jones potential at zero temperature. It studies the surface-order energy, the selection of a common crystal orientation and the limiting Wulff shape. The programs verify finite inequalities. The analytic and geometric arguments require independent review.

## Verification materials

**Version 1.0.0** · 15 December 2026

The updated audit checks the starting points and both bounds of each tail record, the leaf count of every profile, and the type and endpoints of each margin interval. The generator and both certificates are unchanged from [the revision cited in the manuscript](https://github.com/Knitua/LJ-Crystallization/tree/e01602b45c5613d33670c6629b4d46332fa258d4).

| Part of the manuscript | Files | What they check |
| --- | --- | --- |
| Appendix A | [shifted.py](anc/shifted.py), [224-bit record](anc/shifted224.json), [320-bit record](anc/shifted320.json) | Interpolation bounds, contact intervals and tail estimates |
| Appendix B | [packing_check.py](anc/packing_check.py) | A local packing estimate at a closest pair |
| Appendix C | [flux.py](anc/flux.py) | The triangle circulation inequality |
| Sections 5–6 and Appendix E | [bounds.py](anc/bounds.py), [audit.py](anc/audit.py) | Surface estimates, geometric constants and certificate coverage |
| Second implementation | [lj_check.js](anc/lj_check.js) | Integer and fixed-point checks of the principal numerical bounds |
| Regression tests | [test_audit.py](anc/test_audit.py) | Acceptance of both original certificates and rejection of 28 corrupted copies |

## Reproduce the results

Use Python 3.12 with assertions enabled and Node.js 24. The commands below use a POSIX shell. On macOS, replace `sha256sum` with `shasum -a 256`. On Windows, Git Bash provides `sha256sum` and `cmp`. Use `py -3.12 -m venv .venv` and `. .venv/Scripts/activate` for the environment setup in Git Bash.

The [top-level checksums](SHA256SUMS.txt) cover every tracked file except the manifest itself. The [ancillary checksums](anc/SHA256SUMS.txt) cover the programs, tests, instructions and certificates in `anc/`.

```sh
sha256sum -c SHA256SUMS.txt
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
cd anc
sha256sum -c SHA256SUMS.txt
python audit.py shifted224.json shifted320.json
python test_audit.py
python bounds.py
```

For a full run, stay in `anc/`, regenerate both certificates under separate names and compare them with the originals. See [anc/README.txt](anc/README.txt) for the expected bounds.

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

The [verification log](verification-log.txt) records the software versions, numerical bounds and byte comparisons. Both regenerated files matched the originals byte for byte.

## Build the manuscript

From the repository root, run XeLaTeX twice to resolve the table of contents and references.

```sh
xelatex -no-shell-escape -halt-on-error -jobname=Planar_LJ main.tex
xelatex -no-shell-escape -halt-on-error -jobname=Planar_LJ main.tex
```

The bibliography is included in `main.tex`. Typesetting and computational verification run separately.

## Licenses

The verification code and tests use the MIT license. The certificates and documentation, including the verification log, use CC BY 4.0. Both licenses exclude the manuscript (`Planar_LJ.pdf` and `main.tex`). See [LICENSE](LICENSE) for scope and attribution.
