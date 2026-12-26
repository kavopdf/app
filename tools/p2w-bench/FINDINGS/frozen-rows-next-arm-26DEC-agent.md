# Frozen rows — next untried arm and the cheapest path to closure (26 Dec 2026)

Read-only. Repo `kavopdf/app` shallow clone; `tools/p2w-bench/ATTEMPTS.json`, `GATE-SNAPSHOT.json`,
`FINDINGS/`. Nothing modified, nothing built, nothing pushed.

Attempt tallies are `skip.attempts_for()` (the sibling-sum rule: `defect-group-big:margin` 5 +
`defect-group:margin` 1 = **6**), limits are `skip.limit_for()` (`defect-group-big` 10,
`defect-group` 6). Closure routes: (a) the row's own Google check goes to 0 of 244
(`findings-group.py::closed_is_measured`, the annotation precedent), or (b) the attempt limit is
reached and the row is skipped (`skip.py`).

## The eleven rows

| # | row | att/limit (left) | last arm tried | what it measured | next untried arm (finding) |
|---|---|---|---|---|---|
| 1 | `defect-group-big:chars-missing` | 4/10 (6) | scoped `wps:txbx` hoist with the stamp-path guard (`Ctx.inStamp`), attempt 4, 26 Dec 07:16 | 32 of 244 docxml moved; Google **8 docs gained, `20_numbered_list_separate_column_txtpos` 36→42/42 CLEAN**, 2 lost, **refusals 0→5** (322, 330, 331, eq-matrix-05, magazine-2col) → reverted | **in-place hoist flush** — flush hoisted lines inside the block loop, not at the end of `pageBody` (`DocxWriter.java:3963`; one-line form: `while (!ctx.hoistB.isEmpty() && blockTop(block) >= 0f && minY(ctx) < blockTop(block)) flushHoist(sb, ctx);`) — `hoist page-budget-26DEC-agent.md`, restated in `26DEC-CHARS-MISSING-ATTEMPT-4-THE-SCOPED-TXBX-HOIST-CLEARS-20-NUMBERED-AND-REFUSES-FIVE-26DEC-fixer.md`. Expensive (new placement construct; the docxml risk is `26_text_overlap` and the google-safe anchor rule). The hoist scope it replaces was named in `chartxbxhoist-01-26DEC-TXBX-HOIST-SCOPED-IS-THE-UNTRIED-ARM-FOR-CHARS-MISSING-agent.md` and is now spent |
| 2 | `defect-group-big:column` | 3/10 (7) | `FINDINGS/TXT-P2-RAISED.patch` (162 lines, `PdfToWord.mergeRaisedFragments` + call site), attempt 3, 26 Dec 01:19 | "THE LAST UNTRIED ARM IN THIS ROW IS INERT ON THE WHOLE CORPUS": 0 of 244 docxml changed, 0 of 244 `.txt` sha256 differ, restamp 244 scored / 0 newly clean | **none named.** Both earlier attempts were the same family: `TXT-RESIDUAL-REBASED` (attempt 1, txt 240→241 clean, refused on the docx leg) and its Google re-measure (attempt 2, 3 gained / 7 lost Google checks, 2 clean docs lost). No untried lever is named in any finding |
| 3 | `defect-group-big:encoding` | 1/10 (9) | `/ActualText` substitution keyed by `Tm` x in `verify_txt.py`, attempt 1, 24 Dec 04:15 | census 1028→1037 chars, word became `పిల్లూడా`, t12 still 1 invented → reverted | **census from `get_texttrace()` + `/ActualText` applied in content order** (not keyed by x) — `defect-group-big:encoding-24DEC-SCRIPT-TELUGU-03-T12-IS-A-CENSUS-GAP-24DEC-fixer.md` ("What the next attempt must not do: key the declaration by x"). Expensive: a new census construct in the measurer, not the engine |
| 4 | `defect-group-big:field` | 3/10 (7) | `FINDINGS/TXT-P3-JUSTIFIED.patch` (justified word-gap split, 68 lines, `PdfToWord.toLines`), attempt 3, 26 Dec 01:46 | 26 of 244 docxml moved; Google 6 checks gained / **20 lost**, Google-clean `checkbox-mixed-07` 42→40; `.txt` 1 newly failing → reverted | **none — and none should be spent.** `26DEC-FIELD-51-FIELD-VALUES-THREE-FAILURES-ARE-DISPLACEMENT-NOT-LOST-VALUES-26DEC-fixer.md`: the 3 remaining `51_field_values` failures are displacement (`18_displacement`, cluster 3 hairline) and the 041122 1-pt `w:sz` split, so "the row closes the only way left: its attempt limit (10)". See also `24DEC-AGENT-FIELD-GROUP-OWNS-NO-GOOGLE-CHECK-24DEC-agent.md` |
| 5 | `defect-group-big:font` | 3/10 (7) | hunk 1 alone of `22DEC-041122-...-Tf-IS-NOT-THE-SIZE` (`if (g.size > 0f && g.sizePt >= 2f*g.size) g.size = g.sizePt`), attempt 3, 26 Dec 01:33 | 2 of 244 docxml moved (041122 + Fillable); **both REFUSED in Google and LO** (12 pages against the source's 9) → refusals 0→2 both gates | **none named.** Attempt 2 already spent the other half (emission only: LO refusals 0→2, 7 docxml moved); the 22 Dec patch is refuted at both doses. The stagA read calls it the cheapest *attempt* (`stagA-01-THE-12-UNDECIDED-ROWS-...-23DEC-agent.md` §5) but that patch is now spent |
| 6 | `defect-group-big:table` | 5/10 (5) | v2 pre-table spacer (`w:line`→1) gated on `Ctx.pageHasPicture`, attempt 5, 26 Dec 01:02 | 127 of 244 docxml moved; Google +11 checks gained / 13 lost, **3 new page-count refusals** (330, 344, 406) → "the v2 spacer lever is closed" | **no untried engine lever.** `26DEC-table-next-arm-agent.md`: "none — every named engine lever on this row is refuted" (18 levers tabulated). The one thing it would take is a **measurement-side** page-side band test in `tablechecks.py` (`_page_rects:67-71`, `measure:180-190`) to kill the proven false positive on `75_merged_header_cell_three_columns` — "not an attempt I can spend" under this row |
| 7 | `defect-group:audit` | 3/6 (3) | `charter.py --write`, one line in `FIXER-BRIEF.md` ("211 scored"→"212 scored"), attempt 3, 25 Dec 10:25 | `charter --check` exit 0, "every field agrees with its second source"; kept, commit `551c544eb`. No engine change | **none.** Keyword bucket, **zero `.patch` files** (`stagA-01-...-23DEC-agent.md`; `defect-group-audit-24DEC-AGENT-READ-KEYWORD-BUCKET-24DEC-agent.md`). Vacuous: no Google check carries the key |
| 8 | `defect-group:colour` | 4/6 (2) | per-baseline colour-mark pick — rank `PdfToWord.ColourWalker.colourAt()` candidates by `|perp|` before the `along` rule, attempt 4, 26 Dec 05:20 | 5 of 244 docxml moved; Google `text-held-twice-shadow-text` **42/47→43/47 (+`13_text_colours`)**, LO 42→44, **0 lost, 0 refused**; REFUSED by the p2w debt ratchet: `share@5 56.12 → 59.95` | **re-measure `RANKING.csv` on engine `108b18688a15b3fc` for `form16-part-b` alone** — `26DEC-COLOUR-ATTEMPT-4-THE-PER-BASELINE-MARK-PICK-CLEARS-13-AND-THE-RATCHET-REFUSES-IT-26DEC-fixer.md`: its `share@5 3.74→33.86` is the tree's own (its docxml did not move under the arm) and `gate.py` calls the arm's own rise "within noise" (floor 6.8, delta +3.83). If 33.86 stands, the 25 Dec FOOTERGAP landing is the suspect. The lever itself was named in `26DEC-colour-next-arm-agent.md` |
| 9 | `defect-group:image` | 2/6 (4) | zip-clock determinism (`DocxWriter.entry()` + `FIXED_ZIP_TIME`, 27 lines), attempts 1–2, 24 Dec | same PDF twice 2 s apart: HEAD gave two sha256, patched gives `36d234c1` both runs; 0 of 244 `.docx` moved → **LANDED** | **none.** "Group owns no Google check so no document goes clean from it" (attempt 2 reason); no check in `verify_google.py` owns pictures — `stagA-01-...-23DEC-agent.md` marks the row UNDECIDABLE |
| 10 | `defect-group-big:margin` | 6/10 (4) | `w:sz<8` left-border inset scoped to one-line cells (`fitsOneLine()` in `DocxWriter.table()`), attempt 5, 26 Dec 05:20 | 77 of 244 docxml moved; Google **0 gained / 0 lost** (3311→3311 passing check-instances), LO 0/0 → inert | **none — "Do not re-spend"**: the `sz<8` border-inset lever is closed in all three forms (attempt 2 unguarded, attempt 4 wrap-count guard, attempt 5 one-line scope) — `26DEC-MARGIN-ATTEMPT-5-THE-ONE-LINE-SCOPE-IS-INERT-77-0-0-26DEC-fixer.md`. The `-Dp2w.nofootpart=1` probe was recorded as a probe, not an attempt |
| 11 | `defect-group-big:stamp` | 1/10 (9) | `patches/stamp-angle-in-xfrm-rot-22DEC.patch` — the tilt written as `<a:xfrm rot=lineAngle>`, default ON (`-Dp2w.stampRot=0` off), attempt 1, 23 Dec 18:57 | 11 docxml moved; Google **10 docs +10 checks, all `35_rotation`, 0 lost**; LO 9 of 10 gain it, `15_stamp_on_scanned_page` loses `43_within_10pt_x`+`59_shape_anchor`; `regress.py --check` PASS; "Committed `2449c5171` + `6cfe2fd88`, pushed" | **none needed — the attempt LANDED but the ledger says `"outcome": "reverted"` and `"state": "open"`.** Verified in the tree: `DocxWriter.java:487-503` `STAMP_ROT` "DEFAULT ON since 23 Dec 2026", and `benchmarks/gverify/*.json` now fail `35_rotation` on **2 of 244** only (`03_stamp_vertical_90deg`, `04_stamp_180deg_upside_down`). `26DEC-closA-01-...-26DEC-agent.md` flags it: "the reason text says LANDED but the recorded outcome is reverted" |

## Ranked shortlist — cheapest remaining path to closure

**1. `defect-group-big:stamp` — zero attempts, zero code, zero conversion.**
The fix is already in HEAD (`STAMP_ROT` at `DocxWriter.java:503`, default ON since 23 Dec) and its
own check `35_rotation` fails on 2 of 244 records, down from the 10 documents attempt 1 gained on.
The only thing holding the row open is a ledger record: `ATTEMPTS.json` → `defect-group-big:stamp`,
`attempts: 1`, `history[0].outcome: "reverted"`, `state: "open"`, against a reason string that reads
"LANDED, first attempt on this row … Committed 2449c5171 + 6cfe2fd88, pushed". Closing it is a
state/outcome correction (and, if a check-route close is wanted, `35_rotation` is the check its
findings name — it still fails on 2 docs, so the close is "the fix landed", not "the check is 0 of
244"). Cost: one file edit and a re-read; no build, no 244-document conversion, no Google run.
Caveat: `26DEC-closA-01` records the stamp row's own check set as empty in the 48-check registry, so
no measurement can close it — which is exactly why the record is the only cost.

**2. `defect-group:colour` — 1 attempt, one document re-measured, no engine change.**
Only 2 attempts remain (4/6) and the single untried lever was measured on 26 Dec to do what a colour
fix must do: gain `13_text_colours` in **both** renderers on `text-held-twice-shadow-text`
(Google 42/47→43/47, LO 42→44), 0 lost, 0 refused. It was refused only by the p2w debt ratchet, on
a rise (`56.12→59.95`, +3.83) that `gate.py` itself calls within noise (floor 6.8) — and the same
full re-measure surfaced `form16-part-b 3.74→33.86` on a document the arm did not touch. The next
arm named in `26DEC-COLOUR-ATTEMPT-4-...-26DEC-fixer.md` is therefore a **one-document**
`benchmarks/gate.py`/RANKING re-measure on `108b18688a15b3fc` (warm soffice cache): if the debt is
the tree's own, the same 5-document arm can be re-run and the gain lands. Cheap because the lever is
already written, the arm's docxml set is 5 documents, and no new construct is involved. Note the row
still needs `13_text_colours` to go from 34 failures to 0 to close by measurement, so a landing here
buys a check, not the row — the row's exit is the 2 remaining attempts.

**3. `defect-group:audit` — 3 attempts to its skip, and each attempt has cost minutes.**
3/6, so three more recorded attempts close it by limit. It is an INFRA keyword bucket with **zero
`.patch` files** and no Google check carrying the key (vacuous), so nothing it can do will move a
document; its three attempts so far were a debug-print sign fix (25 min), a `selfcheck.py` change
(4.4 s after, 0 TIMELINE lines added) and a one-line `charter.py` edit — all cheap, one of them
kept (`551c544eb`). There is nothing left to measure and nothing to build, so the cheapest route is
three small, honest non-engine attempts and the skip. (Cheaper still per attempt than the two rows
above it only in that it needs three of them.)

**Why the rest are not cheap.** `defect-group-big:margin` (4 left), `defect-group-big:table`
(5 left), `defect-group-big:chars-missing` (6 left), `defect-group-big:column`, `:font`, `:field`
(7 left each) and `:encoding` (9 left) have either **no untried lever named** (table, margin,
column, font, field, image) or a lever that is a **new construct** (chars-missing's in-place hoist
flush; encoding's `get_texttrace()` content-order census). With no lever, exhausting the limit is
not cheap — it is that many runs of nothing, and `26DEC-table-next-arm-agent.md` and
`26DEC-MARGIN-ATTEMPT-5-...-26DEC-fixer.md` both say so in terms ("Do not re-spend"; "not an
attempt I can spend").

## Open questions

- Whether the fixer's owners accept a bookkeeping close for `defect-group-big:stamp` (the landing is
  in HEAD and in `benchmarks/gverify`, but the row's own check set is empty in the registry, so
  `closed_is_measured` cannot certify it) — only the owner of `skip.py`/the gate can rule on that.
- Whether the measurer's owner wants the `tablechecks.py` page-side band test that would clear
  `64`/`65` on `75_merged_header_cell_three_columns`; `26DEC-table-next-arm-agent.md` leaves that
  open and it is not this row's attempt to spend.
