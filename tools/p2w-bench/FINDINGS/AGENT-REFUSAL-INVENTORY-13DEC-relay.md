# Agent: Refusal inventory (id: Refusal inventory)

**13 Dec 2026, relay slot.** Deployed as one of the two required agents.

The 16 Google refusals and 7 LibreOffice refusals, cross-referenced: **4 in both**, 12 Google-only,
3 LibreOffice-only (`78_mixed_english_devanagari_line`, `legal-indian-court-03`, `script-tamil-01`).

    both       041122-Account_Opening_Form              9 -> 12 G / 10 LO
    both       Account_Opening_Form_Fillable_filled     9 -> 12 G / 10 LO
    both       newsletter-3col-header-footer            1 ->  2 G /  2 LO
    both       newspaper-2col-fullwidth-headline        1 ->  2 G /  2 LO
    G only     Prakashan_Print_Fidelity_Handbook       10 -> 13 G / 10 LO
    G only     59_landscape_mixed_portrait              2 ->  3 G /  2 LO
    G only     + 300_prescription_rx, 330_cad_drawing_sheet, 363_warranty_card, 401_trifold_brochure,
               bus-timetable-station-left-times-right, eq-matrix-05, itr-computation-with-slab-table,
               price-list-2col-dense-right-aligned, price-list-right-aligned-amounts,
               script-devanagari-heavy-08         all 1 -> 2 G, LO already 1

`want` is the source PDF's page count (`gverify.py` sets `want = _pages(src)`), confirmed against the
PDF for the six whose sources are in the tree. The other ten come from the release-asset corpus zips
and are not locally verifiable.

Note the pair where the renderers disagree on the *rendered* count: the two `Account_Opening_Form`
documents are 12 in Google and 10 in LibreOffice against a 9-page source, so Google is not uniformly
the worse of the two there.
