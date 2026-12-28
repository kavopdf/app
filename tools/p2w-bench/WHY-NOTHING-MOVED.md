Stage C, both refusal counts 0, snapshot CLEAR, Google clean 30 of 244 and LibreOffice 77 of 244.

Nothing moved because the only class that can move the clean count was skipped and the class it was
skipped behind has no engine-visible separator. classpick.py read the ceiling at 38 of 244 and said in
terms that no class it could hand out reaches 243: 206 documents fail 18_displacement, which skip.py
had skipped at 48 attempts. The run reopened it (skip.py --reset 18_displacement); the ceiling now
reads 244 of 244 with 0 documents held back.

No attempt was recorded because no change was built. Two sub-agents answered the two questions that
decide whether a 18_displacement attempt is worth building, and both answers are negative and
specific: (1) over 2 806 single-threshold predicates on 50 engine-visible quantities, nothing
separates the 4 documents the pBdr arm gained from the 5 it lost - the only separator is Google's own
med_dy (gains 107-191 pt, losses 9-21 pt), and the arm's row-height term is 2-3 pt for three of the
four gains, so the gain is not a row-height effect; (2) 27 of the 53 solo-18 documents carry no drawn
insideH table at all, so the pBdr arm cannot reach them.

The one number this run adds: on 313_power_of_attorney the auto line box the engine writes assumes
1.15 em (AUTO_LINE_EM, DocxWriter.java:323) and Google lays 1.20 em for 10 pt DejaVuSerif - a measured
+0.50 pt per line ramp, 78 of 244 documents are w:lineRule="auto"-dominant.

LATER IN THE RUN: one attempt was made and reverted - 18_displacement attempt 49, AUTO_LINE_EM
1.15 -> 1.20 (DocxWriter.java:323), built a70af7e44c6b5af1, 193 of 244 docxml moved, all 193 scored
in Google: 4 documents became CLEAN (310_court_judgment, 313_power_of_attorney, 321_auditors_report,
334_patent_document) but 38 lost a check, 2 became page-count refused (370_offer_letter,
Prakashan_Print_Fidelity_Handbook) and LO lost 60 check-instances. REVERTED: engine back at
d18f7d0f42813e8d, corpus reconverted, both stores restored, gverify --report Google 30 of 244 /
LibreOffice 77 of 244, refused 0 both.
