# 18_displacement: the spacer split is a real 2.1 pt lever, and the construct gate refuses it

**04 Dec 2026, fixer slot 15:23 IST. Every number here is Google's.**

## Why this was worth a slot

17 of the 24 documents that fail `18_displacement` and nothing else carry at least one **split spacer** —
the empty paragraph that holds the gap above a table. Scanned out of the built `.docx` with a regex on
`<w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing … w:before="S" … w:line="L" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/></w:rPr>`
(`S>0, L>1`), the gap on those documents is 81–813 tw, i.e. 4–41 pt.

The engine spends `SPACER_SPEND_FRAC = 0.70` of that gap into `w:before` and leaves 30 % in `w:line`
(`DocxWriter.java:6191`). `w:before` is honoured 1:1 by Google; `w:line` on an `sz=2` mark is laid at
`2.5873 * max(L/240, 0.06)` pt. At `L = 0.3·gap` that is 6.5 % of the gap, so the reader draws
**0.765 · gap** and every table under a split spacer sits **0.235 · gap** too high — 0.9–9.5 pt on the
documents that are one check from clean.

The spend that makes Google draw the whole gap is not a new constant. Delivery is
`before + 0.0646 · (want − before)`, which equals `want` only at `before = want`. So `spend = want`.

## The arm, and what it measured

`spendTw = min(wantTw, max(round(0.70 · wantTw), roomTw))` — the whole gap where the page's own ink leaves
the room (`roomTw` is still computed at `DocxWriter.java:6186` and was dead), never less than the 70 % the
27 Nov five-document sweep measured clean. `before + line` still equals `spacerTw` to the twip, so
LibreOffice and Word lay the identical page and only Google moves.

Converted with the patched engine, uploaded, converted to a Doc, exported and scored in Google — five
documents, one batch:

| document | before | after | Δ worst |
|:--|:--|:--|--:|
| `403_crossword_puzzle` | 41/42, n_out 14, worst **10.57 pt**, med_dy −7.7 | 41/42, n_out 14, worst **8.44 pt**, med_dy −5.6 | **−2.13 pt** |
| `eway-bill` | 46/47 | 46/47 | 0 |
| `343_air_waybill` | 41/42 | 41/42 | 0 |
| `marksheet-university-consolidated` | 46/47 | 46/47 | 0 |
| `320_balance_sheet_statutory` | 46/47 | 46/47 | 0 |

**No document got worse. One moved 2.13 pt toward the source. None became clean.**

The reason is visible in the emitted XML: `roomTw` binds hard. `403`'s spacer went from
`before=813, line=349` to `before=868, line=295` — 55 tw of the 349 it wanted, because the page had
55 tw of room. `320` and `306` reached the full spend (`line="1"`); `marksheet`'s three spacers did not
move at all (`roomTw ≤ 0.7·want`). So the lever is real but small on most of the population: the
shortfall is in the ROW heights under the table, not in the gap above it.

## The gate refused it, and the gate is right

    python3 tools/p2w-bench/regress.py --check
    REFUSED - a construct Google ignores has spread:
    w:before-any: 21614 instances, the mark is 21602

The change moves twips out of `w:line` and into `w:before`, so it spreads a construct on the
`google_safe.py` list by 12 instances. **No override, and none was attempted.** The engine change and
the five store rows stamped with the patched build (`fff1cf42f11777c1`) were reverted, so HEAD stays
`ffc0602ac3221d26` and every verdict in the store still belongs to a build that exists.

## What the next run should take from this

1. **The pre-table gap is not the 18_displacement defect on the solo documents.** It is worth 2.1 pt on
   the one document with a 40 pt gap and 0 on the rest. Do not spend another slot on it unless
   `google_safe.py`'s `w:before-any` mark is raised first, which is a decision about the gate, not a fix.
2. **The previous slot's lead is already implemented.** `18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md`
   says "the single-paragraph path above it does not use them" — it does:
   `DocxWriter.java:6952-6985` places a single-paragraph cell from `cellBaseY − rowTopPagePt` with the
   same `wantPt >= LINE_BASE * size` bound the multi-paragraph path uses at `:7098-7106`. That lead is
   exhausted, not open.
3. **The residual is the ROW, and `roomTw` proves it.** `marksheet` needs +2.56 pt on two rows and its
   spacers could not move at all; the same 2.5–3.0 pt appears as whole-row out-runs. A lever has to add
   to a row's `w:before` in the 40–60 tw band from the page's own measurement, and the only one that
   exists (`cellBaseY − rowTopPagePt`) is already applied.
4. **The Google loop cost 6 minutes for five documents** end to end this slot: `upload` →
   `GOOGLEDRIVE_CREATE_FILE` → `EXPORT` → `DOWNLOAD` → `gverify.py --collect`, all six created and
   exported in one `asyncio.gather`.
