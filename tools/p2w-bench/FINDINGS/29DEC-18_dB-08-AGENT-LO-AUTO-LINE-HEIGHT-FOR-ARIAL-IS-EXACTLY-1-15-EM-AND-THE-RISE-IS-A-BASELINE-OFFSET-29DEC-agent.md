# 18_dB-08 — LibreOffice's auto line height for the Arial-substitute face is exactly 1.1500 em

Synthetic document (Arial 11 pt, w:line auto), soffice 7.4.7.2 -> PDF, PyMuPDF baselines:

| w:line (auto) | pitch at 11 pt | em |
|---:|---:|---:|
| 240 | 12.65 pt | 1.1500 |
| 237 | 12.35 pt | 1.1227 (LO rounds the multiple to whole twips; 235-237 all give 12.35) |

- Arial is substituted by Liberation Sans. **1.1641 em is the DejaVu Sans/Serif ratio** (12.80 pt at
  11 pt), not the Arial one — so LO_BOX_EM = 1.1641 must not be used for the Arial auto box.
- LO's first baseline in a 240-auto box is **0.936 em** below the box top (ascent + line gap);
  Google's is 0.905 em. HEAD exact-hairline: 0.5 pt = 0.8 x the 0.65 pt hairline (LINE_BASE holds).
- Simulated plain auto box at 11 pt, source pitch 14.0 pt: HEAD and the arm both advance exactly
  14.0 pt per paragraph, with a CONSTANT **-2.2 pt** on every rewritten paragraph's first baseline.
  No per-line or per-paragraph accumulation. The ATT57 "advance drift" does not exist at w:line=240.
