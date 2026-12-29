# 18_dA-12 — what in 410 vs 412 decides the sign of the baseline term (Arial ascent box)

Measured on this pod (LibreOffice 7.4.7.2, engine 315bbe2480f682a8, arm d5e1f6538), reproducing the
ATT57 table to the digit (410 0.00/1.20/0.01, 412 0.00/0.00/2.00).

- 410: 7 rewritten Arial paragraphs on ONE page (6 x 12 pt + 1 x 11 pt), one continuous chain.
- 412: 15 rewritten paragraphs over 5 pages (5 x 14 pt titles + 10 x 11 pt), the chain restarts per page.
- HEAD baseline displacement is 0.00 pt on both — not the discriminator.
- share@5 is an integer-pixel EDT at 150 dpi: 5 px = 2.40 pt, and the arm lifts every rewritten line
  ~2.1-2.6 pt, i.e. it sits ON the threshold. The outcome is whether the rasterised shift rounds to
  6 px: 410's largest line is a 12 pt line at the end of a 6-paragraph chain (2.50-2.60 pt at k=0.2);
  412's is the 14 pt title at the top of each page (2.49 pt at k=0.2, 2.69 at k=1).
- The k dial moves the realised LO baseline only 0.1-0.2 pt (not 0.8 x the hairline): the w:before
  drops 0.5 pt while the taller box's ascent rises ~0.4 pt.
- Both documents are within 0.09 pt of the boundary at their best k. NO single constant satisfies
  both; what would clear both is removing the ~0.17 em base offset itself.
