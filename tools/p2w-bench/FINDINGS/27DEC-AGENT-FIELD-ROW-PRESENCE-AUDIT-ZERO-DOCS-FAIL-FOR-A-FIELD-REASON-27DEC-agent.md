# FIELD-ROW-PRESENCE-AUDIT — `defect-group-big:field` and `51_field_values`

Read-only audit, 27 Dec 2026. Repo `kavopdf/app` at `1a6c4a58e3e6` (depth-1 clone). Nothing in the
repository was modified, no Google upload was made, no attempt was recorded.

**Question.** Is the field-specific defect that the group's findings describe measured present
anywhere in the 244-document corpus, or is every remaining failure of `51_field_values` attributable
to another construct?

**Verdict (one line): 0 of 244 documents fail `51_field_values` for a field-specific reason — on all
three failing documents the answer text is present in the emitted `.docx` and is drawn in the
render, displaced in y; the check is a y-position failure on 3 of 3.**

---

## 1. Row state

`tools/p2w-bench/ATTEMPTS.json` → `defect-group-big:field`: `attempts: 3`, `state: open`,
`last_attempt: 2026-12-25T20:16Z`. Its own check is `51_field_values`
(`tools/p2w-bench/verify_google.py:1879-2123`).

## 2. What the committed Google store says

`benchmarks/gverify/*.json`, 244 records, all `status: ok`, 28 clean on Google.

| fact | count |
|---|---:|
| records in the store | 244 |
| records that mention `51_field_values` at all | 3 |
| records with `51_field_values` in `failed` | **3** |
| records that pass it | 241 |
| records carrying a `detail` key | **0** |

The three, verbatim from the committed records:

| document | passed/total | failed checks | `51_field_values` detail in the store |
|---|---:|---|---|
| `601_fillable_admission_form` | 38/42 | 17_matched_runs, 18_displacement, 23_line_pitch, **51_field_values** | **none — no `detail` key** |
| `checkbox-acroform-08` | 39/42 | 17_matched_runs, 18_displacement, **51_field_values** | **none — no `detail` key** |
| `Account_Opening_Form_Fillable_filled` | 24/47 | 23 checks incl. **51_field_values** | **none — no `detail` key** |

Two corrections to the brief's premises, both measured on the committed files:

* **The records do not carry a `detail` key.** `0` of `244` do. `gverify.py:1028-1040` would write
  one (`rec["detail"] = {k: d["detail"][k] for k in fails if k in d["detail"]}`) but no committed
  record has it, so the store was last written before that code path ran.
* **Even if it had, it would not name the failing fields.** The `51_field_values` detail dict is
  `{"state", "widgets", "empty", "unreadable"}` (`verify_google.py:2123-2125`). The per-widget list
  `f_bad` is printed to stderr only, truncated to 8 (`:2119-2122`). The two field names quoted below
  come from `FINDINGS/26DEC-FIELD-51-FIELD-VALUES-THREE-FAILURES-ARE-DISPLACEMENT-NOT-LOST-VALUES-26DEC-fixer.md:47-51`,
  not from the store.
* Engine label in the store is `dc5072e4a11656a6` (238 records) / `60fe837710dee002` (the 6 `eq-*`
  records). The brief's `108b18688a15b3fc` is the engine named in `ATTEMPTS.json` for 26 Dec.
* The committed `.docx` corpus build matches the store's `docxml` hash on **160 of 244** and differs
  on **84**, including `Account_Opening_Form_Fillable_filled` (committed `ad407583cb5b52dd`,
  measured `53ce828842e90e65`). `601` (`3d345e0f6096d1db`) and `checkbox-acroform-08`
  (`b73ace93228828d9`) match exactly.

## 3. What I measured

1. **Source side** — re-implemented `verify_google.py`'s `51_field_values` source half verbatim
   (`field_value`, `field_ink`, `field_words`, the same constants) over the three source PDFs in
   `/scratch/input`, to reproduce the denominators and the asked/empty partition. It reproduces all
   three recorded denominators exactly (3, 6, 142 asked).
2. **`.docx` side** — parsed `word/document.xml` of the committed corpus build
   (`tools/engine-verify/--help/*.docx`, 244 files) for the value runs, their `w:sz`, their
   paragraph `w:spacing` and their tab/table structure; `docx_flat()` as the check itself defines it.
3. **Render side** — the Google export PDF is not in the repo and no Google upload is permitted, so
   the render proxy used is **LibreOffice 7.4 exporting the committed `.docx` in this sandbox**, run
   through the same check code. This is a proxy and is labelled as one everywhere below. It is a
   *stronger* discriminator than Google for this question: LibreOffice honours
   `w:lineRule="exact"`, so a document whose only problem is Google's line-box treatment passes
   there, while a document whose `.docx` has lost or fragmented its value fails there too.
4. **Cross-check against the committed store's own `displacement` block**, which lists the runs the
   Google measurement found out of tolerance, with their `dy` in points.

## 4. Per-document table

| document | 51 verdict in store | asked / empty (widgets) | answers failing | value in `.docx`? | where the render draws it | LO proxy of the committed `.docx` | cause |
|---|---|---:|---:|---|---|---|---|
| `601_fillable_admission_form` | FAIL 38/42 | 3 / 8 (11) | 2 (`category`, `enclosed_1`) | **yes** — `General` as one run, ticks as two ZapfDingbats `3` runs | present, `General` **dy +94.20 pt** (store), tick runs below their boxes | **3/3 pass** | flow displacement (hairline `w:line="11..13" w:lineRule="exact"`) |
| `checkbox-acroform-08` | FAIL 39/42 | 6 / 7 (13) | 2 (`member_name`, `membership_no`) | **yes** — `Sundar V. Raghavan`, `LM-2017-33842`, both single intact runs | present, **dy +50.58 / +61.43 pt** (store), one field row low | **6/6 pass** | flow displacement (same construct) |
| `Account_Opening_Form_Fillable_filled` | FAIL 24/47 | 142 / 210 (352) | 28 | **yes** — 7pt runs (`jalapur`, `89`, `jsw246444946`, `726bwksii` intact; `hsjw862`→`hsjw`+`862`; `8469164578494949`→5 runs; `Gautam`→`autamA`) and 5 ZapfDingbats `3` ticks | present, **19–78 pt above** its rect (LO proxy) | **114/142, 28 fail** — same count, same two names, same `ink=True text=False` flags as the recorded Google detail | y displacement (the vertical flow is collapsed by 1,766 runs at `w:sz w:val="2"`, 1 pt) |

### 4.1 `601_fillable_admission_form`

* Source: 11 widgets, 3 asked. `category` ComboBox rect (258.0, 249.0)–(539.0, 264.0) with `General`
  drawn at (258.0, 244.9)–(311.4, 265.5); `enclosed_1` / `enclosed_2` CheckBox rects at
  (48, 327)–(57, 336) and (48, 347)–(57, 356), each drawing the ZapfDingbats tick `3`.
* Recorded Google detail (26 Dec): `2 of 3 … category (ink=False text=False); enclosed_1 (ink=False
  text=True)`.
* `.docx` (19 paragraphs): paragraph 8 is `\tCategory \tGeneral` — the value is a **15 pt run** at
  tab stop 5160 tw; paragraphs 11 and 12 carry the two ticks as `ZapfDingbats` runs of the character
  `3` at `w:sz 18`. Every paragraph is `w:before="229..988"` + `w:line="11|12|13"
  w:lineRule="exact"` (0.55–0.65 pt).
* Store displacement: `med_dy 105.3`, `worst_dy 187.4`, **19 of 19 runs out**; the run
  `General` (size 15.0) is listed with **dy 94.20 pt** — the value is in the render, 94 pt low.
* LO proxy on the same `.docx`: **3/3 pass** (both ticks and `General` land in their rectangles) —
  the defect is the renderer's line box, not the value.

### 4.2 `checkbox-acroform-08`

* Source: 13 widgets, 6 asked (2 text + 4 ticked check boxes).
* Recorded Google detail: `2 of 6 … member_name (ink=False text=False); membership_no (ink=False
  text=False)`.
* `.docx` (16 paragraphs): paragraph 3 `\tFull name: \tSundar V. Raghavan`, paragraph 4
  `\tMembership number: \tLM-2017-33842` — both values **intact single runs** at `w:sz 20` (10 pt),
  each paragraph `w:before="587" w:line="13" w:lineRule="exact"`.
* Store displacement: `med_dy 98.7`, `worst_dy 175.0`, **20 of 20 runs out**; `Sundar V. Raghavan`
  **dy 50.58**, `LM-2017-33842` **dy 61.43** — the two source rows are 30 pt apart, so a ~50–61 pt
  shift puts each value one field row low (this is exactly the recorded `text=False`: no render word
  inside the source rectangle, not "absent from the docx").
* LO proxy: **6/6 pass**.

### 4.3 `Account_Opening_Form_Fillable_filled`

* Source: 352 widgets, 142 asked, 210 provably empty. Recorded Google detail: `28 of 142 …
  txt_p1_Date (ink=True text=False); txt_p1_Branch_Name (ink=True text=False); …` — the other 26 are
  **not stated anywhere in the repository**.
* `.docx`: 28 tables, 192 text boxes, **1,766 runs at `<w:sz w:val="2"/>` (1 pt)**, no run-level
  absolute positioning. Values, as emitted:

  | widget | `/V` | what the `.docx` holds |
  |---|---|---|
  | `txt_p1_Branch_Name` | `jalapur` | one intact 7 pt run |
  | `txt_p1_Branch_Code` | `89` | one intact run |
  | `txt_p1_CKYC_No` | `jsw246444946` | one intact run |
  | `txt_p1_PF_NO` | `726bwksii` | one intact run |
  | `txt_p1_Customer_ID` | `hsjw862` | two runs/paragraphs: `hsjw` + `862` |
  | `txt_p1_Account_No` | `8469164578494949` | five runs: `846` `9164` `578` `494` `949` |
  | `txt_p1_1_Name` | `Gautam` | `autamA` (the `G` and the space sit in other runs) |
  | `txt_p1_Date` | `12/01/2000` | three runs interleaved with the template's own `D`/`M` glyphs: `12/D`, `01/2D`, `000M` |
  | 5 ticked check boxes | `Yes` | five ZapfDingbats `3` runs |

* Store displacement: `med_dy −38.7`, `worst_dy 621.1`, **802 of 841 runs out**, all 9 pages bad.
* LO proxy on the committed `.docx`: **114/142, 28 fail** — the same count and the same first two
  names and flags as the recorded Google detail. Every failing value is **found in the render,
  above its rectangle**:

  | value | source y | LO render y | rect |
  |---|---:|---:|---|
  | `jalapur` | 118.2 | 50.4 | 117.3–130.0 |
  | `hsj` + `862` | 151.5 | 82.8 | 150.6–163.3 |
  | `jsw246444946` | 168.0 | 117.2 | 167.0–179.8 |
  | `726bwksii` | 192.1 | 146.6 | 191.2–203.9 |
  | `12/` `01/` `000` | 90.7 | 12.8 | 89.7–102.5 |
  | ticks `3` | 188.5 / 279.4 / 296.4 | 138.2 / 259.9 / 269.4 | — |

* Composition of the 28 (LO proxy): **10 carry a declared `/V`** (7 text values + 3 ticked check
  boxes, all `ink=True text=False` except the ticks, which are `ink=False text=True`); **18 have an
  empty `/V`** and are asked only because the source draws its own template words inside the box
  (`DD/MM/YYYY` fragments, `FIRST`, `S T D`, `PreĤx`) — pure layout failures.
* One diagnostic, in the sandbox only, on a copy: raising the 1,766 `w:sz=2` runs to `w:sz=14` moves
  `jalapur` from y 50.4 to 99.5 and `hsj`/`862` from 82.8 to 144.2 and takes the page count 9 → 13.
  So the y positions are governed by the 1-pt runs, i.e. the same class-level font/flow construct
  that the font row measured and refused (attempts 2 and 3) — and the value is never missing.

## 5. The one field-adjacent construct that is present, and why it does not change the count

`Account_Opening_Form_Fillable_filled` does hold **fragmented** values (`12/D`+`01/2D`+`000M`;
`hsj`+`862`; five digit runs; `autamA`). That is a text-merge/emission artefact of the value itself
and is the only place in the corpus where a value is not a single contiguous string. It does not
make the check fail for a field reason on the measured evidence: those same values sit 19–78 pt
above their rectangles in a renderer that honours the `.docx` exactly, so the rect test fails on y
alone; and the one widget whose value is intact and still fails (`txt_p1_Branch_Name`, `jalapur`,
one 7 pt run) is displaced 68 pt. The value-loss question is settled by presence: all 10 valued
widgets of the failing set — 7 text values and 3 ticked check boxes — have their answer text in the
`.docx`, and so do all 5 ticks the document carries.

## 6. Answer

**0 documents fail `51_field_values` for a field-specific reason.** The three failures are, on
every piece of evidence available read-only:

* `601_fillable_admission_form` — value present in the `.docx`, drawn 94.2 pt low in Google (store),
  3/3 correct under a renderer that honours `w:lineRule="exact"`.
* `checkbox-acroform-08` — both values present as intact runs, drawn 50.6 / 61.4 pt low (store),
  6/6 correct in the same proxy.
* `Account_Opening_Form_Fillable_filled` — all values present and drawn, 19–78 pt above their
  rectangles; 28 of 142 fail in the LO proxy exactly as 28 of 142 fail in Google.

No widget in the corpus has an answer that the engine failed to emit; no failure is a widget, an
appearance-stream, a ZapfDingbats-face or a `w:sz` emission defect in the value itself.

## 7. Evidence that would be needed to close the row by measurement

The pipeline closes a frozen row by measurement only when its check is measured failing on 0 of 244
documents. Today it is 3 of 244, and the three failures are downstream of the class-level flow
displacement, so no field-level change can reach 0. What would be needed, stated as measurements:

1. **A Google re-measure of all 244** (the store restamped on the engine in the tree) in which
   `51_field_values` fails on 0 — which requires the y displacement itself to be gone on these three
   documents. For `601` and `checkbox-acroform-08` that means Google laying the sub-point exact line
   as the declared value instead of a full line box; for `Account_Opening_Form_Fillable_filled` it
   means the vertical flow not collapsing around the 1-pt runs. Both were measured and refused on
   the `defect-group-big:font` row (attempts 2 and 3) and by the auto-flow probes.
2. **The full failing-field list for `Account_Opening_Form_Fillable_filled`** — 26 of the 28 names
   are not recorded anywhere. Recoverable only by a re-measure with the stderr line kept in full (or
   a `detail` that carries `f_bad` instead of the 4-key summary), since the Google export PDF is not
   in the repo.
3. **The Google export PDFs for the three documents committed alongside the store**, so that
   `field_ink` / `field_words` can be re-run read-only without an upload — today the only way to
   obtain the per-widget detail is to upload the `.docx` to Google again, which this audit was
   forbidden to do and which the record's own `f_bad[:8]` truncation would defeat anyway.
4. **A `detail` key actually present on the records** (0 of 244 today), which is what the brief
   assumed was already there.

## 8. Limits of this audit

* The Google export PDFs are not in the repository, so the render side of the check was measured
  against a **LibreOffice export of the committed `.docx`** in this sandbox, not against Google.
  The three Google verdicts are quoted from the store; the per-answer detail for Google is quoted
  from the 26 Dec finding file, which kept two names per document.
* The committed `.docx` for `Account_Opening_Form_Fillable_filled` differs from the `docxml` hash in
  its Google record (84 of 244 differ), so its `.docx`-side and proxy figures describe the committed
  build, not byte-for-byte the build Google measured; the agreement of the count (28 of 142) and of
  the two named answers and their `ink`/`text` flags is what ties them together.
* `601_fillable_admission_form`'s `/V` values live on the parent field, so the check's own
  `field_value()` returns `""` for them; they are scored through the `drawn` branch, which is the
  branch that applies. This does not affect the verdicts.
* Nothing was measured for the other 241 documents beyond confirming that their store records do
  not list `51_field_values` as failed.
