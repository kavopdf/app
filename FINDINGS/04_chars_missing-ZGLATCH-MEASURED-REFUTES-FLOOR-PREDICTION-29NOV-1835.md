# `04_chars_missing` / the anchor latch — the floor sweep's prediction is refuted, and the boxes are not the floor's

**Measured 29 Nov 2026, 18:10-18:25 IST, on engine `f4ce54f257d15f1c` (HEAD).** Two things were measured:
the miss each anchored line is anchored for (`-Dp2w.zgtrace=true`, a new stderr instrument), and what a
separate latch threshold does to the box count (`-Dp2w.zglatch=N`, new, default 0 = today's behaviour).
The patch for both is `FINDINGS/04_chars_missing-ZGLATCH-ERR-INSTRUMENT-29NOV-1806.patch`; it also carries
the `18_displacement` ruled hunks, because that patch was applied in the same tree when the diff was taken.

## 1. The prediction this run was sent to test

`FINDINGS/04_chars_missing-ZGANCHOR-OFF-MEASURED-3DOCS-145400-relay.md` closed with a test and a
prediction:

> "Prediction, stated before the run: raising the floor keeps `69_two_col`'s share where it is and still
> clears the boxes on the two column documents, because their anchored errors are 108-139 pt, not 8-24 pt."

**Refuted.** The anchored errors of the two column documents are 13.5 pt and 34.6 pt. Nothing in the
anchored set is in the 108-139 pt band except one line of `Prakashan_Print_Fidelity_Handbook`.

## 2. What each document is actually anchored for

One conversion per document, `java -Dp2w.zgtrace=true -cp out:... ConvertOne <pdf> <out>`, engine
`f4ce54f2`. `err` is `landY - b.y` — how far LOW the flow would have put the line. `boxes` is
`grep -c wps:txbx` on the emitted `word/document.xml`, and it reproduces the 29 Nov census exactly
(124 / 102 / 72 / 704 / 378 / 74), so the instrument and the census agree on the same tree.

| document | anchoring lines (site, err pt) | boxes |
|:--|:--|--:|
| `policy-2col-spanning-section-heading` | flowFromBox 13.5 | 124 |
| `academic-paper-ieee-2col-abstract` | flowFromBox 34.6 | 102 |
| `69_two_col_legal_numbered_clauses` | flowFromBox 15.5 | 72 |
| `magazine-2col-pullquote-spanning` | **none** | 74 |
| `Prakashan_Print_Fidelity_Handbook` | flowFromBox 33.9, 57.0, 128.7; flowRow 6.6 | 704 |
| `041122-Account_Opening_Form` | flowFromBox 34.3, 20.2 | 378 |

**The ratio is the finding.** One 13.5 pt miss produces 124 boxes; one 34.6 pt miss produces 102; one
15.5 pt miss produces 72. The box count is not proportional to the number of misses — it is proportional
to the number of lines AFTER the first miss on that page, because `PAGE_POSITION_ON_ANCHOR` latches the
page. `magazine-2col-pullquote-spanning` has 74 boxes and **no zero-gap anchor at all**, which is the
proof that a second latch exists.

## 3. The latch is not the floor's, and the floor cannot move these boxes

A separate latch threshold was added — `ZERO_GAP_LATCH_PT` (`-Dp2w.zglatch`, default 0.0, so HEAD is
byte-identical) — which lets ONE anchored line keep its box while the flow keeps the page, unless the
miss is a whole line-height. At 24 pt:

| document | boxes, HEAD | boxes, zglatch=24 | latch miss | verdict |
|:--|--:|--:|--:|:--|
| `policy-2col-spanning-section-heading` | 124 | **120** | 13.5 | **4 boxes removed, 120 stay** |
| `academic-paper-ieee-2col-abstract` | 102 | 102 | 34.6 | unchanged, as predicted |
| `69_two_col_legal_numbered_clauses` | 72 | **60** | 15.5 | 12 removed |
| `magazine-2col-pullquote-spanning` | 74 | 74 | none | unchanged, as predicted |
| `Prakashan_Print_Fidelity_Handbook` | 704 | **618** | 33.9/57/128.7 | 86 removed |
| `041122-Account_Opening_Form` | 378 | **264** | 34.3/20.2 | 114 removed |

**`policy-2col` loses 4 boxes of 124.** Its zero-gap latch is no longer taken, and 120 boxes remain, so
the boxes on that document are produced by the **wide-gap** latch (`extra * TWIPS_PER_PT > gapCapTw`,
`DocxWriter.java:4590`), not by the zero-gap one. That is an inference from the count, not a trace of the
wide-gap branch, and it is the next thing to measure — but it is enough to say that **the floor sweep the
last run proposed cannot fix `policy-2col`**, whatever value it is given: raising the floor only removes
anchors, and the anchor whose removal was supposed to clear 124 boxes accounts for 4 of them.

**The trade is therefore not a threshold at all.** For `policy-2col` the choice is between a page that
flows (41/42, recall 100%, share@5px 51.03) and a page that is positioned (34/42, recall 8.52%,
share@5px 57.25). Six points of share@5px is what 8 checks and 91.5% of the text layer are being paid
for, and `regress.py`'s ratchet is written against share@5px. **A run that lands this must decide whether
share@5px is the right axis to defend here**, which is pending item 6 of `pending.py` ("share@5px
conflates more ink, some of it far, with the same ink, further") arriving from the other end.

## 4. What is now known about the gate (measured, not argued)

The `18_displacement` ruled patch (`FINDINGS/18-DISPLACEMENT-RULED-PERROW-BORDER-29NOV.patch`, which
clears `303_discharge_summary` and `342_packing_list` to 47/47 in Google) was applied to HEAD and the
whole corpus converted on it: **214 of 214 converted, 0 failed, stamp `8009f2fa9ecf9047`, in 4 slices of
250 s** (55/55/55/49 documents). The gate's conversion leg therefore passes on that patch.

It still cannot commit, and the reason is not the conversion:

* `benchmarks/p2w.py --budget 250` scored **0 of 213** in its first slice (`measured 0/213 remaining
  213`), so `rank.py --dry-run` refuses with "no per-document measurement ... nothing has been measured on
  this tree" and `benchmarks/RANKING.csv` is never republished for the new engine.
* `rank.py` is the producer and it exists (commit `48467687`). **Nothing calls it.** `pod-prep.sh` runs
  `corpus-slice.py` and stops; `regress.py --check` calls `corpus-slice.py` and `google_safe.py` and
  nothing else. The chain convert -> publish -> stamp has its middle link on disk and uninvoked, which is
  the same "prerequisite that is not called by the thing that needs it" that `pod-prep.sh`'s own header
  complains about.

**So the single highest-value change in this repository right now is not an engine change.** It is a
caller: `pod-prep.sh` must run `benchmarks/p2w.py` to completion and then `rank.py`, before the hook asks
`regress.py --check`. Until that exists, every Google-proven patch in `FINDINGS/` is unlandable and every
run ends with the same report.

## 5. What would prove this wrong

* A `policy-2col` conversion with `-Dp2w.zglatch=24` that shows the 120 remaining boxes entering through
  the zero-gap branch. It does not: that branch takes one line at 13.5 pt.
* A document where raising the floor to 24 removes most of its boxes. `041122` (-114) and `Prakashan`
  (-86) are the two that do move, and neither was predicted to.

## 6. Addendum, 19:30 IST — one document measured in Google, after the report was written

`041122-Account_Opening_Form` converted with `-Dp2w.zglatch=24` on the same tree, published at
`probe/zglatch-29nov` (sha256 `85bdb69aafb85c33`), uploaded to Drive, exported, and scored by
`verify_google.py`: **24 of 47 FAIL**. Boxes 378 -> 258 on this tree (the ruled `18_displacement` hunks
were applied too, which is why it is 258 and not the 264 of the sweep table above).

**There is no before number and this is why it is not a move.** `041122-Account_Opening_Form` is listed in
`UNMEASURED-GOOGLE.json`: it has never had a Google measurement, and its render draws 11 pages against the
source's 9, so it sits in the "not scored - page count did not match" bucket. A number with nothing to
compare against is a baseline, not a result. What it does establish is that the route works end to end from
this pod: publish -> Drive create -> export -> score, in about four minutes, with the scoring step needing
more than the probe's default 90 s timeout on a 9-page, 2.2 MB export.
