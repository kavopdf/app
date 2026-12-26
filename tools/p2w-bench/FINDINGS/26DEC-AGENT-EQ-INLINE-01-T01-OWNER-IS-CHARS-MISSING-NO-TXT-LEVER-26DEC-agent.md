# eq-inline-01 / .txt `t01_word_accuracy` — owning frozen row and the actual fault

Read-only research, repo `kavopdf/app` shallow clone (`git clone --depth 1`), 26 Dec 2026.
Nothing was built, converted or modified; the one measurement run was `verify_txt.compare()` on the
single document already in the tree (`benchmarks/corpus-extra/eq-inline-01.pdf` against
`tools/engine-verify/--help/eq-inline-01.txt`), which reproduces the reported **92.3** exactly.

---

## (1) The owning frozen row: **NONE of the seven**

`python3 tools/p2w-bench/snapshot.py` prints the snapshot's 11 still-owed rows:

    defect-group-big:column, :encoding, :field, :font, :table, defect-group:image,
    defect-group-big:stamp, regression:60_page_border, regression:itr-computation-with-slab-table,
    regression:332_bom_on_drawing, regression:333_datasheet_spec_tables

The seven named in the question are the seven defect-group rows in that list.

`tools/p2w-bench/findings-group.py` assigns a topic per FINDINGS file from its **name** (weight 10)
and **body** (weight 1, capped 3) (`topic_of()`, NAME_WEIGHT/BODY_WEIGHT/BODY_CAP at the bottom of
the file). Running the seven `--key` queries shows exactly **one** file about this document's `t01`
in any of the seven groups:

| group key | eq-inline-01 file it holds | what that file claims |
|:--|:--|:--|
| `font` | `tools/p2w-bench/FINDINGS/23DEC-eq-inline-01-TXT-T01-THE-LOSS-IS-SUPERSCRIPT-PLACEMENT-NOT-LIGATURES-23DEC-fixer.md` | the loss is "superscript placement" in `TxtWriter` run ordering |
| `column` | `TXT-P2-RAISED.patch`, `TXT-T02-NO-SAFE-RULE-05DEC-agent.md`, `TXT-RULER-WAS-MEASURING-BBOX-TOP-05DEC-agent.md`, `23DEC-THE-TXT-STORE-WAS-FIVE-DOCUMENTS-BEHIND-THE-ENGINE-23DEC-fixer.md` | t02/t08 ruler and txt-store staleness — none about t01 |
| `encoding` | `26DEC-ENCODING-ATTEMPT-2…`, `26DEC-ENCODING-ATTEMPT-4…`, `26DEC-encoA-01-…`, `23DEC-THE-TXT-LEG-IS-THREE-DOCUMENTS…` | these name eq-inline-01 only in the failing-document census; the landed encoding change fixed `script-telugu-03` (t12), not this document |
| `table`, `field`, `stamp`, `image` | no file about this document's t01 | — |

The file that actually diagnoses the fault —
`FINDINGS/23DEC-EQ-INLINE-01-LOSES-ELEVEN-WORDS-IN-THE-MODEL-23DEC-fixer.md` — the same
`topic_of()` puts in **`chars-missing`**, not in any of the seven:

    defect-group-big:chars-missing   10 / 10 attempts   (skip.py attempts_for / limit_for)

That row is already exhausted and no longer appears in the still-owed list. The three further
eq-inline-01 files that name the mechanism sit in `ledger` and `text-position`
(`txt-eq-inline-01-A-open-401-trifold-B-ROW-MATE-CLAIM-23DEC-fixer.md`,
`23DEC-THE-ROW-MATE-ARM-IS-INERT…`, `09DEC-EQ-INLINE-01-THE-CUT-NOT-THE-FOLD…`), which are not
among the seven either.

The one candidate inside the seven, the **font**-group file, is refuted by measurement — see (2):
the missing characters are exactly two dropped source lines, and the superscript/regrouping
tokens it counts all have their characters present.

So: **no row among column / encoding / field / font / table / stamp / image owns this failure.**

---

## (2) The actual fault

### What the check charges

`tools/p2w-bench/verify_txt.py`:

* `MIN_ACCURACY = 99.0` (:209); `CHECKS` list at :251.
* `t01_word_accuracy` is computed at :2832–2877: `sw, tw = _words(src_text), _words(txt_text)`,
  `lost = sum((Counter(sw) - Counter(tw)).values())`, then a **cap** — if the non-space character
  deficit `src_c - txt_c` is empty, `lost = 0` (:2871–2876) — and
  `acc = round(100.0 * (len(sw) - lost) / len(sw), 1)` (:2876), pass at `acc >= 99.0`.
* `_words()` at :316 strips control characters to a separator via `_CTL` (:309), on **both** sides.

Measured on the document as it stands (via `verify_txt.compare`):

    t01_word_accuracy (100, 92.3, False, True)
    source tokens 248, lost 19, character deficit 27 (non-empty -> the cap does NOT fire)

### The concrete missing words

The character deficit is **exactly** the two fragments below (verified: `Counter` of the deficit
equals `Counter` of the two fragments' non-space characters — 27 characters, `same? True`):

| source line (page 1) | source text | what the `.txt` holds |
|:--|:--|:--|
| 8 | `… the two relations gives v2 = u2 + 2as, which is` | `.txt` line 15 ends `gives v2`, line 16 starts `convenient when…` — **`= u2 + 2as, which is` is absent** |
| 18 | `m/k, so a sti\x1ber` | `.txt` line 31 ends `2`, line 32 starts `spring shortens…` — **`m/k, so a sti er` is absent** |

(Source text read from the PDF text layer; the `\x1b` is a declared control character that
`_CTL` turns into a separator on both sides, so `sti` + `er` are two source tokens and the
`.txt`'s `sti ness` is **not** a fault — it matches the source's own `sti\x1bness`.)

Token accounting of the 19 lost tokens (`Counter(sw) - Counter(tw)`, `sw` = 248):

* **11 tokens / all 27 missing characters** — the two dropped lines:
  `=`, `u2`, `+`, `2as,`, `which`, `is` (source line 8) and `m/k,`, `so`, `a`, `sti`, `er`
  (source line 18). These are the only tokens whose characters do not exist in the `.txt`.
* **8 tokens** — pure regrouping, every character present: `3πr3` → `πr3` + `3`,
  `2at2.` → `1at2.`, `2mv2,` → `mv2,`, `s−2.` → `s−2` + `.`, `Us` → `U` + `s`,
  `2kx2.` → `kx2.`, `1`, and one `+`. They are charged only because the cap cannot fire while the
  27-character deficit is non-zero.

Because 248 × 0.99 = 245.5, the check needs **at most 2 lost tokens**. Fixing either half alone is
not enough: the model arm alone gives 96.8 (11 recovered, 8 still charged — the number the 23 Dec
finding quotes), and the writer/regrouping arm alone gives 95.6.

### Where the fault is: the shared model, not the `.txt` writer

`app/src/main/java/com/kavopdf/app/engine/PdfToWord.java` (HEAD line numbers):

* `toParagraphs()` claim loop, **:5771–5782** — `b.mate = true;` at **:5780**. A line claims a
  same-baseline field from another column as a row-mate.
* the grouping loop, **:5867** — `if (line.mate) continue;`. Every claimed mate is skipped, and
  `addRowMates()` (**:5936**, guard at **:5937**: `if (group.size() != 1 || line.rowMates == null)
  return;`) only ever runs where a **new** group starts. Here both owners (`time t is s = ut +`,
  `is U`) are joined into the previous paragraph as prose continuations by `sameParagraph()`, so
  they never start a group, `addRowMates()` never runs, and the mates are marked `mate` and dropped
  for good.
  (The 23 Dec finding quotes these as :5796 / :5866 — same code, the file has shifted since.)

The second half — the fragmentation that splits `3πr3` into `πr3` + `3` — is also model-side:
`toLines()` cuts a drawn baseline at `outlier = Math.max(6f, median * 0.85f)`, **:4515** (used at
**:4541**), so every inline-equation gap (6–13 pt here) becomes a line break.

**Proof it is not the `.txt` writer:** the `.docx` for the same document
(`tools/engine-verify/--help/eq-inline-01.docx`) has the identical damage — `"2as"`, `"which"`,
`"m/k"` are all absent, 0 `<w:tbl>`, the fragments as separate paragraphs with their own indents.
The 23 Dec finding states the same: "the .docx has the identical damage … 27 characters missing."

`TxtWriter.java` only serialises the blocks `PdfToWord` produced; it never sees the dropped lines.

### Would a `.txt`-only change fix it? **No.**

The text is gone from the shared model before either writer runs, so no `TxtWriter` change can
recover `= u2 + 2as, which is` or `m/k, so a sti er`; a `.txt`-only weld of the surrounding
fragments would also make the two products disagree.

### Is that change an untried lever for the owning row? **No.**

* The group that owns the finding is `defect-group-big:chars-missing`, at **10 / 10** attempts
  (`skip.py::attempts_for` / `limit_for` on `tools/p2w-bench/ATTEMPTS.json`) — the row is spent and
  is not in the still-owed list.
* The document's own row, `txt:eq-inline-01`, is at **3 / 3** and SKIPPED
  (`tools/p2w-bench/FINDINGS/24DEC-TXT-EQ-INLINE-01-ATTEMPT-3-THE-CLAIMED-FLAG-IS-REFUTED-24DEC-fixer.md`).
* The arms on that row are already measured, not untried:
  * 23 Dec arm 1 (release the claim so an unattached mate is written): `.txt` t01 92.3 → **100.0**,
    txt gate PASS on all 244, but **google_safe REFUSED** — the released line is laid by
    `DocxWriter` through `anchorBox()` as a `wps:txbx`, the construct Google drops
    (`w:drawing` 15 → 16). Recorded in `ATTEMPTS.json` under `txt:eq-inline-01` and in
    `FINDINGS/23DEC-THE-ROW-MATE-ARM-IS-INERT-THE-TEXT-IS-LOST-AT-THE-PROSE-BOUNDARY-23DEC-fixer.md`.
  * 23 Dec arm 2 (`addRowMates` guard `group.size() != 1` → `!isRow(group)`): measured **0 of 244
    documents changed** — the guard rewrite is a no-op.
  * 24 Dec attempts 2, 3, 4 (`Line.mateAttached`, `Line.claimed`): t01 recovers but `t04_structure`
    fails (36 lines vs 33 ceiling) and two new `t12_word_invention` failures appear
    (`69_two_col_legal_numbered_clauses`, `eq-integral-04`); `.txt` clean 240 → 238.
* The only path the FINDINGS leave open is a **docx-writer** question (make a released claimed line
  land in the flow at its measured x instead of in an anchor box), and it belongs to
  `chars-missing` (10/10), not to any of the seven owed rows.

---

## Verdict in one block

* **Owning row among the seven:** NONE.
* **Exact fault:** `PdfToWord.toParagraphs()` drops two source lines of page 1 as claimed-but-never-attached row-mates — `= u2 + 2as, which is` (source line 8; missing between `.txt` lines 15 and 16) and `m/k, so a sti er` (source line 18; missing between `.txt` lines 31 and 32) — 11 of the 19 lost tokens and all 27 missing characters; the other 8 are superscript/fraction regroupings from the `toLines()` gap cut at `PdfToWord.java:4515`.
* **File/method that would change:** `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java` — `toParagraphs()` claim loop (:5771–5782, `b.mate = true` at :5780), the skip at :5867, `addRowMates()` guard at :5937 (plus `toLines()` at :4515 for the fragmentation). Not `TxtWriter.java`.
* **`.txt`-only change could fix it:** No.
* **Untried lever for that row:** No — the owning row (`defect-group-big:chars-missing`) is at 10/10, the document row `txt:eq-inline-01` is at 3/3 and skipped, and every arm above has been built and measured.
