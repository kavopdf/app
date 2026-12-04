PREDICTION (written 17:04, before the build)
Change: DocxWriter.hairlinePt() drops the 0.6485 pt clamp -> box = 0.069 * size for every size.
Mechanism (FINDINGS/04_cB-01-BODY-PARAGRAPH-SUBFLOOR-CHARGE-04DEC.md): the clamp writes a box BELOW
Google's floor, so Google charges 0.069 em instead of the box and each line lands 0.069*size-0.6485 pt
low (0.0415 pt at 10 pt). Unclamping makes the box equal the charge, so the drift is 0.
Expected on 303_discharge_summary (10 pt body, 45 runs, med_dy +0.9, worst +3.05, n_out 4, budget 3):
  n_out falls to <= 3 and the document goes 47/47, IF the drift is the whole residual.
  It does NOT if the +3.05 is local to the signature block.
Falsifier: n_out stays 4 with the same 4 runs -> the sub-floor charge is not this document's residual.
