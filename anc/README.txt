Single-crystal selection and the Wulff shape for the planar Lennard-Jones potential
Jiangjie Qiu, Yijun Li, Wentao Li, Honghao Chen

Reproducing the finite checks
==============================

The source file is main.tex. The bibliography is included inline.
Typesetting the paper does not run the verification programs.
Run the commands below in the anc directory. Use Python 3.12 with assertions
enabled. The interval calculations use python-flint 0.9.0. The packing
calculation also uses NumPy 1.26.4. The second implementation uses Node.js.

    python -m pip install python-flint==0.9.0 numpy==1.26.4

To check the two supplied enclosures and the numerical surface estimates:

    python audit.py shifted224.json shifted320.json
    python test_audit.py
    python bounds.py

The audit reads the recorded bounds and checks coverage and selected
margins. A full verification also requires regenerating the Appendix A
certificates. Use separate output names to preserve the supplied files.

The regression tests check both originals and 14 corrupted copies per
precision in memory. They cover missing tail records, incorrect interval
starts and endpoints, incomplete bounds and inconsistent leaf counts.
No certificate is modified on disk.

    python shifted.py --bits 224 --out rerun224.json
    python shifted.py --bits 320 --out rerun320.json
    python audit.py rerun224.json rerun320.json

On systems with cmp, compare the regenerated files with the originals.

    cmp shifted224.json rerun224.json
    cmp shifted320.json rerun320.json

For Appendices B and C:

    python packing_check.py
    python flux.py

Second implementation:

    node lj_check.js

Do not use python -O. Every command must terminate successfully. The supplied
JSON files are certificate records at two working precisions. A checksum
list for the scripts, data and these instructions is in SHA256SUMS.txt.
From anc/, run shasum -a 256 -c SHA256SUMS.txt or sha256sum -c SHA256SUMS.txt.

Useful checks on the output
---------------------------

A. Contact coverage on both sides of 1 and a weighted Taylor margin > 0.15.
B. Combined upper bound 2677927145145986528997/844072380199772500000 < 3.18.
C. Three-variable verification terminates in 11723 terminal boxes.
Sections 5 and 6. The ten-shell upper bound plus the tail is below 22/15.
The orientation cost left after subtraction is at least 1/50.
Appendix E. The explicit trial layer saves more than 1/2000000 per unit
length. This is only a lower bound on the available saving.

Scope
-----

These checks concern finite inequalities. The mathematical arguments for
the infinite interpolation problem, localization of energy, surface cell,
geometric comparison and passage to the limit are given in the paper and
require independent assessment.
