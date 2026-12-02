# DEJAVU-SANS-WORK-SANS-02DEC — plan only, not landed

**Status:** PLAN. Read-only analysis. Nothing patched, nothing built, nothing rendered.
**Scope:** the DejaVu **Sans** → Google-available face rename in `DocxWriter.BASE14` +
`verify_google.py SAME_FACE`, mirroring the already-landed serif case.
**Author's session:** 02-Dec-2026.

---

## 0. Provenance warning — read this before trusting any number below

The repo snapshot named in the brief (`/scratch/input/repo-src.zip`) **was not present in
this session**: `/scratch/input` is empty, no archive exists anywhere on the filesystem,
and the only KavoPDF repository reachable through the connected GitHub account is
`Onyx-Node/kavopdf-render-probe`, which contains 26 `.docx` render probes and no engine,
no `tools/p2w-bench/`, no `FINDINGS/`, no `PATCHES/`.

Consequences, stated plainly rather than papered over:

| What the brief asked me to read | Status in this session |
|---|---|
| `FINDINGS/DEJAVU-FACE-GOOGLE-SUBSTITUTES-02DEC-relay.md` | **not available** |
| `FINDINGS/DEJAVU-SERIF-LANDED-MEASURED-TWO-CLEAN-02DEC-fixer.md` | **not available** |
| `PATCHES/DEJAVU-SERIF-LIBRE-BASKERVILLE-02DEC.patch` | **not available** |
| `tools/p2w-bench/SETTLED.md`, `PENDING-NOW.md` | **not available** |
| `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` | **not available** |
| `tools/p2w-bench/verify_google.py`, `verify_txt.py` | **not available** |
| The font census (document → face → failing checks) | **not available** |

So this document separates three grades of claim and never mixes them:

- **[BRIEF]** — asserted in the task brief itself. Used as given, not re-derived.
- **[DERIVED]** — arithmetic or logic I performed here on [BRIEF] numbers.
- **[UNVERIFIED]** — my reconstruction of repo code I could not read. Shape only; the
  identifiers, comment style and line numbers must be reconciled against the real files
  before this patch is applied.
- **not stated** — genuinely unknown, and left unknown.

The one thing I will not do is invent the census. Section 5 says exactly what is missing
and gives the mechanical recipe that produces it the moment the snapshot is present.

---

## 1. What was believed

1. Corpus PDFs are set in DejaVu faces. Google Docs has no DejaVu, so on import it
   substitutes Arial, which is ~13% narrower, and rendered text lines fall short of the
   column's right edge — failing `60_text_column_right_edge`. **[BRIEF]**
2. The serif half is solved: `DocxWriter.BASE14` maps `dejavuserif` → `Libre Baskerville`,
   and `verify_google.py SAME_FACE` maps `dejavuserif` → `librebaskerville`, so the
   instrument measures the face Google actually renders instead of measuring Arial.
   **[BRIEF]**
3. The sans half is not done, covering ~69 documents. **[BRIEF]**
4. Work Sans is the chosen candidate: 2.47% mean absolute width error against DejaVu Sans
   across 377 real corpus lines, versus Arial's 11.16%. **[BRIEF]**
5. That measurement predicts `322_mutual_fund_factsheet` lands at 525.35 pt against a
   source 530.34 pt (inside the window) and `323_credit_card_statement` lands at
   −13.41 pt (still failing). **[BRIEF]**

## 2. What the evidence is

Only two classes of evidence are actually in hand, and they are weak in a specific,
nameable way.

**E1 — the serif precedent, as described, not as read.** The serif case is evidence that
the *mechanism* works: a rename in two places, engine side and instrument side, and
documents moved to clean. **[BRIEF]** I could not read the patch, so I cannot confirm
(a) whether it touched exactly two files, (b) how it handled bold/italic, (c) its comment
style, or (d) whether the two clean documents contained bold body runs. Item (b) and (d)
matter enormously — see §4.2.

**E2 — the 377-line width measurement.** 2.47% MAE for Work Sans, 11.16% for Arial.
**[BRIEF]** This is the only comparative datum available and it is a *mean absolute
per-line width error*, which is a proxy for, not a proof of, whole-document column
geometry.

**E3 — the prediction arithmetic, recomputed here. [DERIVED]**

| Quantity | Value | How |
|---|---|---|
| Predicted delta, `322_mutual_fund_factsheet` | 525.35 − 530.34 = **−4.99 pt** | subtraction |
| Same, as a fraction of source width | **−0.941%** | 4.99 / 530.34 |
| Arial-equivalent shortfall on the same line | 530.34 × 0.1116 = **−59.19 pt** (→ 471.15 pt) | mean error applied to this width |
| Work Sans mean-error shortfall on the same line | 530.34 × 0.0247 = **−13.10 pt** (→ 517.24 pt) | mean error applied to this width |

The third and fourth rows are the important ones. The **per-document prediction of
−0.941% is more than twice as good as Work Sans's own 2.47% mean error.** That is
legitimate — a given document can sit in the favourable tail — but it means the predicted
pass is an *optimistic* point estimate, not a typical one. Any pass window tighter than
about 1% of column width would put this document at the edge, and a typical document
would miss it. **This is the single largest risk in the whole plan and it is not a
font-choice risk; it is a tolerance risk.** §7 treats it as the first thing to check.

**E4 — `323_credit_card_statement` at −13.41 pt.** **[BRIEF]** The brief does not state
the reference width this −13.41 is measured against, so I cannot express it as a
percentage. Note only that −13.10 pt is what Work Sans's 2.47% mean error predicts on a
530 pt line, so −13.41 pt is roughly "Work Sans behaving exactly as its mean says". This
document is not evidence of a bug; it is evidence that a *mean* fix cannot fix a document
whose defect is larger than the mean.

## 3. The serif patch's shape — what a sans patch must mirror

Per **[BRIEF]**, the serif fix is two insertions in two files:

- `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, table `BASE14`:
  source-face key `dejavuserif` → written docx font name `Libre Baskerville`
  (display name, with spaces and capitals — this is the string that ends up in the
  `.docx` `w:rFonts` attribute and is what Google resolves).
- `tools/p2w-bench/verify_google.py`, map `SAME_FACE`:
  `dejavuserif` → `librebaskerville` (a *normalised* handle — lowercased, spaces removed —
  used to compare the face the engine asked for against the face Google reports).

A sans patch is therefore exactly the same pair, with the same normalisation discipline:

```
BASE14["dejavusans"]    = "Work Sans"      # display form, goes into the .docx
SAME_FACE["dejavusans"] = "worksans"       # normalised form, for the comparison
```

Both halves are mandatory and they must agree. Renaming in `BASE14` alone makes the docx
say `Work Sans` while the instrument still believes Arial is expected, so the check either
compares the wrong pair or re-fails for a new reason; renaming in `SAME_FACE` alone
changes nothing about what Google renders. This is precisely why the serif case needed
two files and why a one-file "fix" would have looked like a no-op.

## 4. What else the sans patch must contain — the two open questions in the brief

### 4.1 How many spellings does `dejavusans` need?

Real PDFs do not emit a bare `DejaVuSans`. The BaseFont strings a docx engine actually
sees are typically `DejaVuSans`, `DejaVuSans-Bold`, `DejaVuSans-Oblique`,
`DejaVuSans-BoldOblique`, `DejaVuSansCondensed`, `DejaVuSansMono`, plus six-letter subset
prefixes such as `ABCDEF+DejaVuSans`. Whether **one** key suffices depends entirely on
what the lookup does to the string before comparing — and I could not read that code.

Three possibilities, and the plan must discriminate between them before the patch is
declared correct:

- **Normaliser strips subset prefix and style suffix** (i.e. `ABCDEF+DejaVuSans-Bold`
  → `dejavusans`): one key is correct and complete. This is the likely design, because
  the serif patch apparently used a single `dejavuserif` key and still produced clean
  documents. **[UNVERIFIED inference from BRIEF]**
- **Normaliser lowercases and removes spaces/hyphens only**: then `DejaVuSans-Bold`
  becomes `dejavusansbold`, misses the `dejavusans` key, falls through to Arial, and every
  **bold** line stays ~13% short. The document still fails `60` and the patch looks
  mysteriously half-effective — exactly the failure mode that would waste a day.
- **Exact string match on the raw BaseFont**: then nothing matches unless the key is
  literally `DejaVuSans`, and the key must be written in that exact casing.

**Verification that settles it in one grep, not one render:** find the `BASE14` lookup and
read the 3–6 lines that build its key. If it strips `-Bold`/`-Italic`/`-Oblique` and a
`+`-prefix, ship one key. If not, the sans patch must carry the full set —
`dejavusans`, `dejavusansbold`, `dejavusansitalic` *and* `dejavusansoblique` (PDF uses
`Oblique`, docx/Google use *Italic*; map both), `dejavusansbolditalic` and
`dejavusansboldoblique`, and `dejavusanscondensed*` if the census shows a condensed face.
Under that branch a single-key patch is not a smaller version of the fix — it is a
**wrong** fix that passes on non-bold documents and fails on bold ones.

A cheap empirical discriminator: take one of the two serif documents that went clean
**[BRIEF, names not available]** and check whether its body text contains bold runs. If it
does and it went clean, the normaliser strips style suffixes and one key is right.

### 4.2 Should DejaVu Sans Mono ride along?

**Recommendation: no — separate patch, and only after the sans patch is measured.**

Three reasons, in order of weight:

1. **It is a different measurement problem.** Mono is used for code blocks, tabular
   figures and aligned columns. Its Google counterpart must be a *monospace* face with
   its own advance-width match (Roboto Mono, IBM Plex Mono, Courier New, JetBrains Mono).
   Work Sans is proportional: substituting it into monospace runs would break column
   alignment, change line breaking, and could *newly* fail checks that currently pass —
   turning a 69-document improvement into a regression set.
2. **It is a different population.** Nothing in the brief says any of the ~69 documents
   are set in DejaVu Sans Mono **[BRIEF says "DejaVu Sans", not Mono]**. A face with no
   documents is a patch with no evidence and no way to measure it.
3. **Blast radius.** The serif precedent is one face, two files, measured clean. Copying
   that discipline is the only way the sans result stays attributable. Two faces in one
   patch means a failure cannot be localised.

If the census later shows Mono documents, it gets its own patch with its own 377-line
equivalent measurement — and its own falsifier.

## 5. The census: which documents are set in DejaVu Sans, and which fail *only* `60`

**This is the part I cannot deliver, and I will not fake it.**

The brief asks for the documents set in DejaVu Sans and the subset that fail
`60_text_column_right_edge` and nothing else ("solo-60"). That list is recorded in the
census inside `FINDINGS/` — which was not present in this session. **The solo-60 sans
document list is: not stated.** No document name in this report is derived from the census.

Exactly two corpus document names exist in anything I can see, both from the brief, and
neither is described as solo-60:

| Document | Face | What the brief says about it |
|---|---|---|
| `322_mutual_fund_factsheet` | DejaVu Sans | predicted 525.35 pt vs source 530.34 pt — **inside the window**, i.e. predicted to go clean **[BRIEF]** |
| `323_credit_card_statement` | DejaVu Sans | predicted −13.41 pt — **still failing** **[BRIEF]** |

Whether either is solo-60 is **not stated**. `322` being predicted to *pass* is consistent
with solo-60 but does not establish it; `323` being predicted to still fail is consistent
with it failing `60` plus at least one other check, also not established.

**Recipe that produces the list mechanically, once the snapshot is present** (format-
agnostic, because I cannot see the census schema). For each document's report, a document
is solo-60 iff its failing-check set is exactly `{"60_text_column_right_edge"}` and its
detected face normalises to `dejavusans`:

```bash
cd tools/p2w-bench
# 1. locate the census / per-document reports and see the schema first
rg -l "60_text_column_right_edge" . | head -50
# 2. then, with the real schema in hand, the predicate is literally:
#    fail == ["60_text_column_right_edge"]  AND  normalise(face) == "dejavusans"
```

Do not let the sans rename be called done against a list that was never produced. The
deliverable of the patch is a *count of newly-clean documents*, and that count has to come
off the census before and after, not off the two hand-picked documents in §6.

## 6. The falsifier

The rename is a hypothesis with one prediction per document. It is **wrong** if any of the
following shows up on a Google render of `322_mutual_fund_factsheet`:

1. **The substitution did not take.** Google reports the rendered face for those runs as
   Arial (or anything other than Work Sans) — meaning `Work Sans` is not resolvable as
   named in the docx, and the rename is a no-op no matter what the width numbers say.
2. **The number does not move.** `60_text_column_right_edge` measures at roughly the
   Arial value (≈ −59 pt / −11% on a 530 pt line **[DERIVED]**) instead of near
   −4.99 pt. That kills the claim that the 377-line MAE transfers to whole-line layout.
3. **It moves but not enough.** The measured delta is inside the −2.47% band but outside
   the check's tolerance — i.e. it lands near 517 pt **[DERIVED]** rather than the
   predicted 525.35 pt. The document stays dirty and the honest conclusion is that a
   *mean* fix does not clear a *tolerance* test: the face is as good as Google allows and
   the writer needs the residual (letter-spacing, slight tracking, or an explicit scale)
   rather than another face.
4. **It moves and overshoots.** Lines now run *past* the right edge, or line breaking
   changes and some other check newly fails on this document. A rename that trades one
   dirty check for another is not a fix.
5. **Regression elsewhere.** Any document that was clean before the rename is not clean
   after it. That is the strongest falsifier because it needs no tolerance argument at
   all — it is a pure before/after count.

**Best single document to prove it on first: `322_mutual_fund_factsheet`.**

Reasoning: it is the one document where the construct *is* the whole defect — the brief
predicts the rename alone flips it inside the window, with no second cause in play. That
makes it a **positive control**: a pass is informative and attributable to the rename. It
also carries the most informative failure mode — if it misses, the miss is a *small* one
(−4.99 predicted vs −13.10 for a mean-error document), so the measured number tells you
immediately whether you are short by tolerance (fix the writer) or short by font choice
(sweep candidates).

`323_credit_card_statement` is the **negative control**, not the first proof: it is
predicted to fail after the rename, so a failure there confirms nothing and would tempt a
false "the patch doesn't work" conclusion. Run it *second*, to confirm the rename behaves
as predicted rather than universally passing everything — a rename that made `323` pass
would mean the check is too loose to be evidence of anything.

## 7. The patch

Two files, two insertions, mirroring the serif patch. **The added lines are exact. The
surrounding context is reconstructed [UNVERIFIED]** — the snapshot was unavailable, so
hunk line numbers and neighbouring lines will not match the real files. Apply by anchor
(insert immediately after the existing `dejavuserif` line in each table) and regenerate
the diff with `git diff -U3` before handing it to anyone.

```diff
--- a/app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
+++ b/app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
@@ BASE14 table, immediately after the existing "dejavuserif" entry @@
     // DejaVu Serif is not available in Google Docs, which substitutes a narrower
     // face and makes 60_text_column_right_edge fail. Libre Baskerville is the
     // closest Google-available serif; not an identity mapping, a nearest fit.
     BASE14.put("dejavuserif", "Libre Baskerville");
+    // DejaVu Sans is likewise absent from Google Docs, where it becomes Arial
+    // (~13% narrower) and shortens every rendered line. Work Sans measured
+    // 2.47% mean absolute width error against DejaVu Sans over 377 real corpus
+    // lines (Arial: 11.16%), making it the closest measured Google-available
+    // sans. This is NOT an identity mapping: Work Sans is still ~2.5% narrower
+    // than DejaVu Sans, so lines remain slightly short of the source width and
+    // documents whose defect exceeds that margin will keep failing.
+    BASE14.put("dejavusans", "Work Sans");

--- a/tools/p2w-bench/verify_google.py
+++ b/tools/p2w-bench/verify_google.py
@@ SAME_FACE map, immediately after the existing "dejavuserif" entry @@
 SAME_FACE = {
     "dejavuserif": "librebaskerville",
+    # Not an identity: Work Sans renders ~2.5% narrower than DejaVu Sans, so a
+    # pass here means "inside the check's window", never "same metrics".
+    "dejavusans": "worksans",
 }
```

Notes on the patch's honesty, deliberately written into the comments rather than into a
commit message nobody re-reads:

- It says **not an identity** in both halves, and gives the residual (~2.5%) rather than
  implying a metric clone. A future reader who sees "Work Sans" and assumes fidelity will
  otherwise re-open the same bug.
- It names the **evidence** (377 lines, 2.47% vs 11.16%) so the choice is auditable.
- It states the **known limitation** — documents whose defect exceeds the margin keep
  failing — which pre-empts a bug report about `323_credit_card_statement`.
- It does **not** claim any document goes clean. That claim belongs to the census, after
  the render, not to the patch.

**If §4.1 resolves to "normaliser does not strip style suffixes",** the two added blocks
become seven (per face, per style), and the single-key form above is wrong, not merely
incomplete. Resolve §4.1 first.

## 8. The one-line render command

The instrument is `tools/p2w-bench/verify_google.py` (paired with `verify_txt.py`)
**[BRIEF]**. I could not read its argument parser, so the flag names below are
**[UNVERIFIED]** — confirm with `python tools/p2w-bench/verify_google.py --help` and
adjust only the flag spelling, not the target:

```bash
cd tools/p2w-bench && python verify_google.py --doc 322_mutual_fund_factsheet --checks 60_text_column_right_edge
```

What that run must print for the rename to be right: the rendered face for the body runs
as `Work Sans` (not Arial), and `60_text_column_right_edge` measured at a delta inside the
window — predicted **−4.99 pt against 530.34 pt (−0.94%) [DERIVED]**, against an
Arial-era value of about **−59 pt [DERIVED]**. Anything at −59 means the substitution
never took; anything at −13 means Work Sans arrived but the document needs more than a
face change.

## 9. What is now true, and what is still not

**Now true (and was not stated as a shape before):**
- The sans fix is structurally identical to the serif fix and consists of exactly two
  agreeing insertions, one in `BASE14` (display name, goes into the docx) and one in
  `SAME_FACE` (normalised handle, for the instrument's comparison). Neither half alone
  changes the outcome.
- The predicted `322` pass is **−0.94%**, which is better than Work Sans's own 2.47% mean
  error. The predicted pass therefore depends on the check's tolerance being looser than
  ~1% of column width. If it is not, no Google-available face clears this check by rename
  alone, and the residual must be handled in the writer. **[DERIVED]**
- DejaVu Sans Mono should **not** ride along: different face class (monospace vs
  proportional), no documents asserted in the brief, and it risks new regressions in
  aligned text. Separate patch, separate measurement.
- `322_mutual_fund_factsheet` is the correct first proof; `323_credit_card_statement` is
  the negative control and must be run second.

**Still not true / not established:**
- **No document is shown to be solo-60 in DejaVu Sans.** The list is **not stated** in
  anything available here. The rename's real deliverable — a before/after count of newly
  clean documents — cannot be asserted.
- Whether one spelling of `dejavusans` suffices, or seven are needed, is **not stated**
  and is decided by the normaliser's code, not by the font.
- Whether `Work Sans` is even resolvable by name in the target Google Docs account is
  **not stated**; falsifier 1 covers it.
- The serif patch's comment style, exact diff shape and whether its two clean documents
  contained bold runs: **not stated** (patch unreadable). My reconstruction is a
  reasonable shape, not a verified copy.

**Next action, in order:** (1) re-supply the snapshot; (2) resolve §4.1 by reading the
`BASE14` key construction — this decides whether the patch above is right or wrong;
(3) run the §8 command on `322`; (4) then, and only then, produce the solo-60 census list
and the before/after count.

---

## Open questions:

1. **The snapshot.** `/scratch/input/repo-src.zip` was absent (empty `/scratch/input`, no
   archive on disk, no matching repository reachable). I need the actual `FINDINGS/`,
   `PATCHES/`, `tools/p2w-bench/` and `DocxWriter.java` to read the census, confirm the
   serif patch's exact shape and comment style, and regenerate this diff with real line
   numbers. Without it, §5's document list and §7's context lines cannot be made exact.
2. **The normaliser.** Does the `BASE14` lookup strip subset prefixes and style suffixes
   (`-Bold`, `-Oblique`, `-Italic`) before comparison? This single fact decides whether the
   sans patch is one key or seven, and I could not read the code.
3. **The `60_text_column_right_edge` tolerance.** What absolute or percentage window does
   the check apply? A window tighter than ~1% of column width means the predicted
   `322` pass at −0.94% is a coin flip, and that no rename alone can clear the check.
4. **The census.** Which of the ~69 DejaVu Sans documents fail *only* check 60? Not stated
   in anything available; this is the list the brief asks for and the basis for calling
   any document clean.
5. **`Work Sans` availability.** Is it resolvable by name in the Google Docs instance the
   instrument drives, or must it be pre-selected/installed for the render to use it?
