# THE FACE TABLE WOULD MISS HALF THE CORPUS ON ITS OWN KEYS, AND THREE OF THE SEVEN REFUSALS ARE DOMINATED BY A FACE NOBODY HAS MEASURED

**17 Dec 2026, relay slot (:10). Read-only analysis, two sub-agents plus a local parse of the seven
converted `.docx`. Nothing under `app/` was changed.**

## 1. What each of the seven refused documents actually emits

Parsed from `/scratch/work/p2w/out/<name>.docx` → `word/document.xml`, every `w:rFonts`
`ascii/hAnsi/cs/eastAsia` value counted, `word/styles.xml` `docDefaults` read separately.

| document | runs | faces as the engine writes them (count) | docDefaults |
|---|---:|---|---|
| `041122-Account_Opening_Form` | 4069 | `Effra` 3564, `Effra-Medium` 135, `Webdings` 6 | Calibri |
| `Account_Opening_Form_Fillable_filled` | 4093 | `Effra` 3543, `Effra-Medium` 135, `Arial` 51, `ZapfDingbats` 15, `Webdings` 6 | Calibri |
| `Prakashan_Print_Fidelity_Handbook` | 1626 | `Noto-Serif` 1980, `Noto-Sans` 714, `DejaVu-Sans-Mono` 225, `Noto-Nastaliq-Urdu` 84, `Noto-Sans-Symbols2` 24, `Noto-Serif-Devanagari` 21 | Calibri |
| `330_cad_drawing_sheet` | 156 | `DejaVuSans` 120 | Calibri |
| `eq-matrix-05` | 220 | `CMEX10` 168, `CMR10` 129, `CMMI10` 84, `CMR8` 51, `F34` 39, `CMSY10` 18 | Calibri |
| `itr-computation-with-slab-table` | 118 | `Arial` 342 | Calibri |
| `script-devanagari-heavy-08` | 51 | `NotoSerifDevanagari` 123, `NotoSans` 6 | Calibri |

## 2. Two defects this census exposes, neither of which was on the list

**2a. The face names the engine writes are not the face names any table is keyed on.**
`loFaceEm` (`DocxWriter.java:961`) and the reverted Google table
(`FINDINGS/PATCHES/17DEC-per-face-google-line-box-REVERTED.patch`) both switch on `"NotoSans"`,
`"NotoSerifDevanagari"`, `"NotoSansDevanagari"`, `"NotoSerifTamil"`. `Prakashan_Print_Fidelity_Handbook`
emits **`Noto-Serif`, `Noto-Sans`, `DejaVu-Sans-Mono`, `Noto-Serif-Devanagari`** — hyphenated. A
`switch` on the exact string returns the default for every one of them, so **the per-face table as
written cannot see the largest refused document at all**, and would have reported "0 documents moved"
for a reason that has nothing to do with the charge. Any face lookup must normalise
(hyphens and underscores stripped, case folded) before it switches, or it is measuring a corpus it
cannot name.

**2b. Three of the seven are dominated by a face nobody has measured.** `Effra` carries 3564 of 4069
runs in `041122` and 3543 of 4093 in the fillable form; the CM faces (`CMEX10`, `CMR10`, `CMMI10`,
`CMR8`, `CMSY10`) plus the unmapped `F34` carry all 220 runs of `eq-matrix-05`. So the two Account
forms and `eq-matrix-05` — three of seven, and six of the eleven surplus pages — cannot be reached by
a face table until `Effra` and the CM faces are measured. `330` (DejaVuSans 1.215), `itr` (Arial
1.200) and `script-devanagari-heavy-08` (NotoSerifDevanagari 1.555) already name a measured face.

**2c. `Calibri` reaches the document through `docDefaults`, never through a run.** Every one of the
seven carries `Calibri` in `word/styles.xml` `docDefaults`, and none of them names it on a run. So a
run with no `rFonts` is laid in a face no run declares — the same class of blindness as 2a, one level
up the style tree.

## 3. The minimal, landable split of the per-face charge — and why it cannot be reached by the
document that made the last attempt fail

A read-only sub-agent mapped every reader of the accumulator (`DocxWriter.java`, 11058 lines, at
`9a5c715`). The result is smaller than `THE-GOOGLE-LINE-BOX-IS-PER-FACE…-17DEC-relay.md` §5.1 assumed:

* `googleExtraTw` is **written** at exactly two places — `:6010` (`flowRow`) and `:6974`
  (`flowFromBox`), both FLOW lines — and **read** once, hoisted at `:2438` into
  `googleExtraTwSeen`. The comment at `:2562` that says `table()` charges it is stale: `table()`
  charges `cellGrowTw` (`:10292`) and `cellGrowPinnedTw` (`:10296`), already a separate accumulator.
* Six arms read it: CELLGAP `:2471`, `pinnedOnlyRewrite` `:2516`, PINNED-GROWTH `:2517`, AUTOSLACK
  `:2779`, BODYGAP `:2825`, EVENSHAVE `:2874`.
* **Only EVENSHAVE's dose is a face property.** Its own comment (`:2845`) says Google lays 1.73 em on
  the Arabic substitute face, "which no constant in this file knows". CELLGAP, PINNED-GROWTH and
  BODYGAP were each measured *with the 1.18 charge* (`:2455`, `:2713`, `:2795`) — BODYGAP's
  `GOOGLE_UNDERCOUNT_TW = 1531` was measured on `76_devanagari_table` itself.
* So the split is: one new `Ctx` field, five resets (`:1749, :2313, :2534, :2688, :2932`), two
  increments beside `:6010` and `:6974`, one hoist beside `:2438`, and **one arm changed** —
  `:2874`/`:2875` read the face-aware number; every other reader keeps 1.18.
* **Why that cannot repeat the last failure:** EVENSHAVE is gated on `carriesRtlText` (`:1164`,
  U+0590–08FF, U+FB1D–FDFF, U+FE70–FEFF). Devanagari is U+0900–097F, which that range does not
  match, so `76_devanagari_table` — the document that lost `share@5` 12.25 → 12.97 to the per-face
  charge — is **structurally outside** the changed arm. Blast radius is RTL pages: in this corpus,
  `77_arabic_rtl_document`.
* One hazard to fix while in there: the reverted patch's `lineFace` returns "the first run that has
  text", and a whitespace-only run has text. `77_arabic_rtl_document` carries three `NotoSans` runs
  and they are `' '`, `'/'`, `'ME/INV/'` — so a Latin space would re-price an Arabic line by
  `(1.362 − 1.18) × size`. Skip whitespace-only runs.

**Not done this run:** the split was not built. An engine change invalidates every measurement in the
store (OWNERSHIP §4b), and the corpus pass that re-establishes it is about 43 minutes; the run had
four measured attempts and a report still to land. The change is specified to the line so the next
run can build it without re-deriving any of it.

## 4. Order of work this puts on the next run

1. Build the EVENSHAVE-only split in §3, with the face-name normalisation of 2a and the whitespace
   skip. It is byte-neutral except on RTL pages and it fixes a measured 0.55-em error on the arm whose
   own comment says no constant knows it.
2. Measure `Effra` and the CM faces with the two-paragraph probe (one upload each). Three of the seven
   refusals cannot be reached before that, and 2a means the table must be re-checked against the names
   the engine really writes before any of its numbers are believed.
3. `script-devanagari-heavy-08`, `330_cad_drawing_sheet` and `itr-computation-with-slab-table` name a
   measured face already and are the three to test any charge change against.
