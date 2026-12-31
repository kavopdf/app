# 18_dA-13 - the fractional auto-line Google box (agent A, 31 Dec 2026)

**Question.** What line box does Google Docs advance for `w:line=200 w:lineRule="auto"`
(w:line != 240), and does re-solving w:line close `53_single_space_body_15_headings`?

**Measured on a real Google render** (release `p2w-probe-line200-31dec`, suffix `l200auto31dec`;
a 56-paragraph probe docx plus the real document before and after the construct edit):

* Arial 10 pt, `w:line=240 auto`: **11.4995 pt = 1.1499 em**.
* Times New Roman 10 pt, same: **11.4995 pt = 1.1499 em**.
* `w:line=200 auto`, both faces: **9.5825 pt = 0.95825 em** — exactly (200/240) x 1.1499, and
  linear in size (19.165 pt at 20 pt; `w:line=216` gives 10.349 pt). No quantisation of the
  0.83333 multiple was detectable.

**Error against 53's 9.980 pt source pitch: -0.3975 pt a line.** Confirmed on the document: 12
lines x 0.3975 = 4.77 pt, the recorded worst run 4.83 pt. A re-render reproduces the committed
verdict exactly (18_displacement FAIL, n_out 7, budget 2, med_dy -2.1, 41/42).

**Construct.** `w:line = round(240 * pitch_tw / (r_g * size * 20))` = 208 (or 209 on the b.size
the writer uses): Google lays 9.966 pt, error -0.014 pt a line, a 28x reduction; LibreOffice
(0.86667 x 11.5 = 9.967 pt) agrees. Result: **42/42 checks pass in Google and 42/42 in
LibreOffice, n_out 0, worst 2.1 pt.**

**Not measured:** other faces at fractional auto lines (only the 1.1499-em pair probed); no
other corpus document re-rendered; no Java build on the pod (the repo's committed engine
output was used; its word/document.xml sha256 dad7be4b... is the build the verdict measured).
