# 25 DEC (fourth run) — `defect-group-big:gate` attempt 10/10: the auto box at Google's own measured face ratio (autoEm 1.36) is worse; row SKIPPED, snapshot 14 → 13

Fixer slot 21:3x IST (25 Dec). Stage B. Frozen row `defect-group-big:gate`, ledger **9 → 10 of 10 →
SKIPPED**. Outcome: **reverted**.

## The lead

The flow-only auto box (`-Dp2w.lineRule=autoflow`, attempts 7/8/9) writes
`before' = before + line − AUTO_LINE_EM·size` with `AUTO_LINE_EM = 1.15` and `w:line=240 auto`.
The 17 Dec per-face measurement (`17DEC-THE-CHARGE-ARM-IS-DOUBLE-COUNTED-…-17DEC-relay.md` §1) shows
Google lays its own line box per face at 20 pt: Arial 1.150, NotoSerif→ArialMT 1.200,
CMR10→OldStandardTT 1.236, NotoSansTamil 1.240, NotoSansDevanagari 1.304, **NotoSans 1.3620**,
NotoSansTelugu 1.3520, NotoSerifDevanagari 1.5550.

So at 1.15 the construct takes 1.15 em out of `w:before` and Google puts back ≈1.36 em on the
common face — a residual of ~0.21 em per line. That dose had never been measured.

## The arm (no source change)

    P2W_PROPS="-Dp2w.lineRule=autoflow -Dp2w.autoEm=1.36" \
      python3 tools/p2w-bench/variant-convert.py /scratch/work/variant/autoem136

244 of 244 converted, **235 of 244** word/document.xml differ from the product. (The conversion was
killed by the 290 s call limit mid post-pass; the five post-passes were re-run over the directory —
244 of 244 in 117 s — before anything was measured.)

    gh release create p2w-autoem136-44-25dec   (44 .docx)
    gcheck.py --tag p2w-autoem136-44-25dec --suffix autoem136-44-25dec \
        --stems-from /scratch/work/exact44.txt --jobs 4 --build-from /scratch/work/variant/autoem136
    -> measured 41 of 44, 3 page_count_refused
       (320_balance_sheet_statutory, 341_shipping_manifest,
        bus-timetable-station-left-times-right)

| on the 41 scored, Google | HEAD | arm |
|---|---:|---:|
| clean | 0 | **0** |
| gained a check | — | 3 |
| LOST a check | — | **29** |
| page-count refusals | 0 | **3** |

**Refuted.** Raising the box constant does not remove the residual — it moves every paragraph up by
0.21 em and 29 of the 44 lose a check. The residual is not one constant error; the face varies per
paragraph, so no single `autoEm` is right for the corpus. Do not build another `autoEm` dose.

## The row's ledger

`defect-group-big:gate` reached **10 of 10 → SKIPPED**. Snapshot: **68 frozen, 14 → 13 still open**.
The row's ten attempts are: (1) snapshot proxy excuse, (2–3) 18_displacement diagnosis and the 415
hairline probe, (4–5) JDK/release-guard instrument fixes, (6) first-line ink ascent, (7–9) the
autoflow arm and its guards, (10, this one) the autoEm dose. None landed a Google check on the 44.

## State at the end

No source change this attempt; engine 108b18688a15b3fc, corpus build unchanged,
`benchmarks/gverify*` restored to HEAD. `gverify.py --report`: 244 verified, **28 pass every check
offered**, **0 refused**; LibreOffice 75. `snapshot.py`: 68 frozen, **13 still open**.
