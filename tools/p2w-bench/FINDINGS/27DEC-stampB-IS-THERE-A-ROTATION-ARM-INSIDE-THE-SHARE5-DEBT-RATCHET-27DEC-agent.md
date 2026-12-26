# `defect-group-big:stamp` — the three answers, with the code that decides them

Read-only read of `kavopdf/app` at HEAD (clone `/scratch/work/CS`). No engine build, no corpus
conversion, nothing modified.

Row state: `ATTEMPTS.json:3144-3179` — `attempts: 4`, `outcomes: ["kept","reverted","reverted","reverted"]`,
`state: "open"`; attempt 2 at `ATTEMPTS.json:3158`, attempt 3 at `:3163`, attempt 4 at `:3168`.
Frozen debt levels: `DEBT-SNAPSHOT.json` → `03_stamp_vertical_90deg` **22.64**,
`04_stamp_180deg_upside_down` **3.28** (snapshot `renderer lo-7.4.7.2-c2cb43f9c758a342`, 171 docs).

---

## (1) The share@5 debt ratchet's threshold — and whether "inside the 6.8 noise floor" is a hard refusal or an artefact

**The threshold is `> frozen + 1e-9` — an absolute, per-document, zero-tolerance comparison.
There is no noise floor in the gate that refused the arm.**

`tools/p2w-bench/regress.py`:

* `debt_problems()` `regress.py:725-775`. For every document:
  * `RAISED`  — `regress.py:767`: `now > before + 1e-9` (the frozen level itself went up)
  * `DEEPENED` — `regress.py:769`: `c > before + 1e-9` (a frozen document measured worse than its frozen level) ← **this is the clause that fired on 03 and 04**
  * `JOINED`  — `regress.py:771`, `UNFROZEN` — `regress.py:773`
* `debt_ratchet()` `regress.py:778-823`: `bad = [p for p in problems if not p[4]]` (`:805`) and the
  printed refusal at `:807-816` — "`N document(s) move the debt and are NOT justified in this commit`".
* The **docx table clause** is a second, independent 1e-9 comparison against the previous commit's
  table: `regress.py:1562` `if pv is not None and c > pv + 1e-9:` → `worse.append(..., "share@5 up ...")`
  (`:1572`), and `:1574` `elif b is not None and c > b + 1e-9 and d not in debt_head:` against the
  15 Nov baseline. This is the "docx: 2 REGRESSION(S) … share@5 up" line in the ledger
  (`ATTEMPTS.json:3158`).
* `grep -n "noise\|6\.8" regress.py` → **one hit, a comment about something else (`regress.py:2408`).**
  The commit gate has no tolerance other than `1e-9`.
* `OWNERSHIP.md:222-243` (§4d, the owner's hard rule, 19 Dec): "A change that makes any document
  worse on any check, on either renderer, is reverted in the run that made it. **It is not frozen,
  not justified, not paid down later** … A PASS that was reached by adding a row to
  `DEBT-SNAPSHOT.json` is not a PASS."

**Where 6.8 actually lives.** `benchmarks/gate.py:123-125`:

    # The measured noise floor of share@5px on documents whose .docx is byte-identical. …
    NOISE_FLOOR = 6.8

used only in `benchmarks/gate.py:128-172` `ratchet()`:
`if delta > NOISE_FLOOR: reg.append(...)` / `elif delta < -NOISE_FLOOR: imp.append(...)` /
`elif abs(delta) > 0.5: within_noise.append(...)` (`:164-166`). That function compares the fresh
table against a **remote baseline CSV** (`urllib.request.urlopen(RAW)`, `gate.py:131-140`) and its
result feeds `S["ratchet"]` → `S["verdict"]` → `STATE.json` (`gate.py:557`, `:591-603`). It writes a
**verdict word**; it is not a commit refusal and it does not exit non-zero for a commit. The
measurement behind the constant is the 30 Nov byte-identical-docx study quoted at `gate.py:144-163`
(30 of 67 movers had byte-identical `word/document.xml`; the largest swing 6.80 points).

**So:** the refusal is **hard and real**, and the phrase "inside the 6.8 noise floor" in the ledger
(`ATTEMPTS.json:3158`; `FINDINGS/26DEC-STAMP-ROT-ONLY-ARM-MEASURED-LO-NEUTRAL-GOOGLE-UNMEASURED-26DEC-fixer.md:4,59-63`)
is the artefact: it is the vocabulary of the **other** ratchet (`benchmarks/gate.py:164-166`), which
would indeed have filed +3.21 and +3.66 under `within_noise` and called the corpus "OK: no
regressions against baseline". `regress.py` — the gate that actually ran — files any rise above
`1e-9` as a regression. Two instruments, two thresholds; the fixer quoted the one that did not
refuse. For attempt 2 the deltas were 22.64 → 25.85 (**+3.21**) and 3.28 → 6.94 (**+3.66**), both
below 6.8 and both refused.

**The only escapes the code offers** (all at `regress.py:725-775`): a `DEBT-JUSTIFIED.json` entry
**added or changed in the judged commit** (`justified_docs()`, `regress.py:534-560` — an entry
already in the parent is "spent"), a renderer-boundary record (`renderer_reseat()`, `:713-722`), or a
page-count-refused document judged in Google (`:757-760`). Attempt 2 had none, and §4d says a
justification is not a legitimate way to land a rise anyway.

---

## (2) Could any variant of attempt 2's rot-only arm keep share@5 at or below HEAD and still clear `35_rotation`?

**No — not within the single-anchor, attribute-only family. The reason is mechanical, not a matter
of tuning.**

* `35_rotation` reads the **.docx**, not the render: `verify_google.py:3562-3730`, helper
  `docx_rot_anchors()` at `verify_google.py:1549-1600`. It accepts a `wps:wsp` anchor whose angle
  comes from `wps:spPr/a:xfrm/@rot` **or** `wps:bodyPr/@vert`, requires each off-level source run to
  be contained in such an anchor's text within `ROT_ANGLE_TOL = 2.0` (`verify_google.py:3614`),
  keep floor `ROT_KEEP_FLOOR = 0.8` (`:3621`), and `ROT_INVENTED_MAX = 0` (`:3629`). That is why the
  attribute alone flips the check (`FINDINGS/26DEC-STAMP-ROT-ONLY…md:13-16,33-34`).
* The rise is caused by the **outline**, not the text. LibreOffice ignores `a:xfrm rot` for a text
  box's text but **does rotate the shape's own outline** (`FINDINGS/26DEC-STAMP-ROT-ONLY…md:38-43,59-63`;
  `FINDINGS/26DEC-STAMP-ATTEMPT-3-…md:9-12`; the same law is written into the writer at
  `DocxWriter.java:8515` and `:8927` ("LibreOffice ignores a:xfrm rot on a text box", D-13/D-16, `:500`)). Attempt 2 lost
  **0** checks in either renderer — the text did not move — and share@5 still rose, so the ink that
  moved is the drawn frame.
* One `a:xfrm` per `wps:spPr`: `rot` cannot be confined to the text. Therefore **every** single-shape
  variant that carries the angle on the shape moves the outline.
* The only single-anchor way to cancel that is to pre-turn the outline by `-lineAngle`
  (**attempt 4**, `ATTEMPTS.json:3168`). It fails on 03 at **23.89 vs 22.64** because the extent is
  the AABB of the turned frame (108.45 × 121.5 pt), the un-turned frame (121.5 × 108.45 pt) does not
  fit, and `pt()` clamps to `[0,cx]×[0,cy]` — `DocxWriter.java:5535-5542`
  (`if (px < 0) px = 0; … if (px > cx) px = cx;`), quoted at
  `FINDINGS/26DEC-STAMP-ATTEMPT-3-…md:64-71` ("Dead end; do not rebuild it"). 04 came out exact at
  3.28; only 03 is the blocker.
* Note the second half of attempt 2's change was load-bearing: the horizontal clamp in
  `anchorShape()` is `if (rotDeg == 0f && wPt < ctx.pageWidthPt)` — `DocxWriter.java:8881` — so a
  non-zero `rotDeg` silently skips it, and 03 is clamped today (`DocxWriter.java:8865-8881`,
  which records "03_stamp_vertical_90deg 1" character recovered by the clamp). Any variant has to widen that
  guard to exact multiples of 90 or it loses 03's clamp.

**The one measured mechanism that does satisfy both conditions is attempt 3's split anchor**, which
is therefore the answer to "name the mechanism": put the outline on anchor A with **no** `rot` and
no `wps:txbx`, and put the text plus `a:xfrm rot=lineAngle` on anchor B as a `prstGeom rect` with
`a:noFill` and `<a:ln><a:noFill/></a:ln>`, both at the same page position and extent
(`FINDINGS/26DEC-STAMP-ATTEMPT-3-…md:14-26`; `FINDINGS/defeB-01-26DEC-IS-THE-SPLIT-ANCHOR-STAMP-ARM-SOUND-26DEC-agent.md:5-11`).
Measured: Google 36 → 37/44 (03) and 36 → 37/42 (04), LO 38 → 39/44 and 39 → 40/42, 0 lost, 0
refused, and **share@5 exactly 22.64 and 3.28** (`FINDINGS/26DEC-STAMP-ATTEMPT-3-…md:33-41`).
It is not rot-only in the single-shape sense — it splits the shape — and it dies on a different
ratchet: `google_safe.py:404-417` refuses **any** per-document construct count above the mark
(`if v > b: bad.append(...)`, no tolerance), against `GOOGLE-SAFE-MARK.json` `docs`
(`03: w:drawing 22, wp:anchor 22`; `04: 16, 16`); the arm read 23 and 17
(`FINDINGS/26DEC-STAMP-ATTEMPT-3-…md:43-57`). The mark is not wrong — HEAD emits exactly 22/16 —
so `--mark --reason` is not the escape hatch (`google_safe.py:382-386`).

---

## (3) A fifth arm — or no fifth arm

**The repository's own answer is "no fifth arm": `FINDINGS/26DEC-AGENT-FROZEN-ROWS-NEXT-ATTEMPT-AND-CLOSABILITY-26DEC-agent.md:41`
("no untried lever; two levers are tried-and-refused by ratchets, not by measurement") and
`:111-120` ("None names a fifth lever").** The other named levers are already measured dead:
`bodyPr vert="vert270"` is worse (LO lays Latin as vertical CJK, 37/44 —
`FINDINGS/26DEC-STAMP-ROT-ONLY…md:23-24`), and attempt 4's pre-turned outline is recorded
"Dead end; do not rebuild it" (`FINDINGS/26DEC-STAMP-ATTEMPT-3-…md:66-71`).

What remains is **not an arm but a ruling**, and the evidence names both:

1. **Construct-mark owner** — accept one extra `wps:wsp` anchor per quarter/half-turn stamp and
   re-mark `GOOGLE-SAFE-MARK.json`, then re-run attempt 3 as-is. This is the question the finding
   puts to the owner verbatim: "is one extra `wps:wsp` anchor per quarter/half-turn stamp
   acceptable? The measurement says it costs no page, loses no check, and the construct is honoured
   by Google" (`FINDINGS/26DEC-STAMP-ATTEMPT-3-…md:59-62`). Two documents in the corpus.
2. **Debt/ownership owner** — accept attempt 2's +3.21 / +3.66 as a sub-noise debt move via a
   `DEBT-JUSTIFIED.json` entry in the same commit plus `regress.py --freeze-debt`
   (`regress.py:812-822`). There is precedent: the 25 Dec margin arm landed with two sub-noise debt
   moves justified and frozen (`FINDINGS/25DEC-MARGIN-BORDER-INSET-SCOPED-SZ8-LANDED-GOOGLE-2-GAINED-0-LOST-25DEC-fixer.md:67-72`;
   `DEBT-JUSTIFIED.json` entries for `340_bill_of_lading` and `Prakashan_Print_Fidelity_Handbook`).
   It contradicts `OWNERSHIP.md:222-243` §4d as written, so it needs the owner, not a fixer.
3. Or a bookkeeping skip of the row on the strength of attempt 1's landing (`STAMP_ROT` is default
   ON at `DocxWriter.java:503`, used at `:8536`), which
   `FINDINGS/26DEC-AGENT-FROZEN-ROWS-NEXT-ATTEMPT-AND-CLOSABILITY-26DEC-agent.md:279-289` says needs
   the `skip.py` owner's ruling.

**If a fifth *measured* arm is wanted, the only unmeasured variant the code supports** (not in any
finding; stated here as a hypothesis, nothing measured) is **attempt 4 re-expressed in
`anchorShape()`'s centre form**. `offXpt = pageX - wPt/2 - (cos*dx - sin*dy)` with
`dx = lx - wPt/2`, `dy = ly - hPt/2` (`DocxWriter.java:8848-8850`). At the top-left form
(`lx = ly = 0`) the box centre — hence the rotation centre — is `pageX - hPt/2` at 90°, i.e. **it
moves with the extent**; that is exactly why the finding says "the extent cannot be widened without
moving the rotation centre". At the centre form the writer already uses for the rotated path
(`anchorShape(box, ctx, boxX, boxY, boxW/2f, boxH/2f, bw, bh, boxRot, …)`, `DocxWriter.java:8646-8649`)
`dx = dy = 0` and the centre is `pageX` for **any** `wPt`. So a pre-turned outline inside an extent
set to the frame's own rectangle (the extent the `rotBox` path already uses: `boxX = frame.cx; boxY = frame.cy; boxW = frame.w; boxH = frame.h`, `DocxWriter.java:8556-8558`)
should fit without `pt()` clamping. Caveats: only 03 is at stake (04 was exact at 3.28); Google was
never measured for the pre-turned family (`ATTEMPTS.json:3168` — "Google not measured - the arm is
refused on the ink number alone"); and this is reasoning from the code, not a measurement.

---

## Files read

* `tools/p2w-bench/ATTEMPTS.json:3144-3179` (row `defect-group-big:stamp`)
* `tools/p2w-bench/FINDINGS/26DEC-STAMP-ROT-ONLY-ARM-MEASURED-LO-NEUTRAL-GOOGLE-UNMEASURED-26DEC-fixer.md`
* `tools/p2w-bench/FINDINGS/26DEC-STAMP-ATTEMPT-3-THE-SPLIT-ANCHOR-ARM-CLEARS-35-ROTATION-IN-BOTH-RENDERERS-AND-THE-CONSTRUCT-RATCHET-REFUSES-IT-26DEC-fixer.md`
* `tools/p2w-bench/FINDINGS/defeB-01-26DEC-IS-THE-SPLIT-ANCHOR-STAMP-ARM-SOUND-26DEC-agent.md`
* `tools/p2w-bench/FINDINGS/26DEC-agent-ROW-RANK-7-FROZEN-ROWS-26DEC-agent.md:152-186`
* `tools/p2w-bench/FINDINGS/26DEC-AGENT-FROZEN-ROWS-NEXT-ATTEMPT-AND-CLOSABILITY-26DEC-agent.md:41,111-120,222-289`
* `tools/p2w-bench/regress.py:725-823,1440-1580,534-560,713-722`
* `benchmarks/gate.py:123-172,440,557,591-603`
* `tools/p2w-bench/google_safe.py:404-452`; `tools/p2w-bench/GOOGLE-SAFE-MARK.json`
* `tools/p2w-bench/DEBT-SNAPSHOT.json`, `tools/p2w-bench/DEBT-JUSTIFIED.json`
* `tools/p2w-bench/OWNERSHIP.md:222-243`
* `tools/p2w-bench/verify_google.py:1549-1600,3562-3730` (`ROT_ANGLE_TOL`/`ROT_KEEP_FLOOR`/`ROT_INVENTED_MAX` at 3614-3629)
* `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:503,8405-8650,8843-8920,5504-5543`
