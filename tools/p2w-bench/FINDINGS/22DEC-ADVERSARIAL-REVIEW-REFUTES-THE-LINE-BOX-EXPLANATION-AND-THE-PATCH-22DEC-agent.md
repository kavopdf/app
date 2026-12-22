# Adversarial review — "the body line box is a pure translation"

Repo `kavopdf/app` @ `e0adcb726fa3c492da44cbd6d5534a382adcb57e`. Nothing modified, committed or pushed.
Everything below is read from committed bytes or measured in my own sandbox (LibreOffice 7.4.7.2, PyMuPDF 2.2).

## What I actually measured (the numbers the rest of this rests on)

`415_base_control.docx` `word/document.xml` sha256 = `e553e5020504190bf01a2b4dd3dceb158c672d5d3eb4e6312061d974d30d7e9b`,
which is byte-for-byte the `/docxml` in `benchmarks/gverify/415_inline_images.json` — so the base arm is the
document the store measured, and the comparison is like-for-like.

| arm | source | Google export (committed PDF) | LibreOffice (my render of the same .docx) |
|:--|--:|:--|:--|
| base | 262.0 / 282.0 | **271.818 / 303.817** (dy +9.82 / +21.82) | **262.001 / 282.001** |
| committed probe `415_probe_linebox.docx` | — | **261.918 / 281.918** (dy −0.08) | **262.001 / 282.001** |
| `make_probe.py` re-run on the base | — | not rendered | **259.601 / 279.601** (moved 2.40 pt) |
| the **patch's** own output (Java port, 1 paragraph moved) | — | not rendered | **262.001 / 279.601** (moved 2.40 pt) |
| patch + `foldTopGapIntoMargin` on a single-page doc with a top gap | — | not rendered | **278.901 / 298.901** vs base 281.401 / 301.401 (whole page 2.50 pt) |

Δ = 260 − 13 = **247 tw = 12.35 pt**. 0.8Δ = **197.6 tw ≈ 198 tw = 9.88 pt**.
Google's *laid* box, fitted from the two committed exports: base `303.817 − 271.818 − 19.35 = 12.649 pt` (1.15 em),
probe `281.918 − 261.918 − 7.00 = 13.000 pt` (the declared 260 tw, exactly).

---

## (a) The assumptions, one by one

**1. Body lines are emitted as `w:line="13" w:lineRule="exact"` and placed by their own absolute `w:before`. — PROVEN.**
`415_base_control.docx` paragraph 2: `<w:spacing ... w:before="387" w:after="0" w:line="13" w:lineRule="exact"/>`;
`spacing()` at `DocxWriter.java:367-369` is the default branch (`before=0`, box carrying the pitch, only under
`-Dp2w.pitchinline=1`, `:363-365`).

**2. "The baseline sits at the box foot." — REFUTED, by the engine and by the render.**
`DocxWriter.java:463` is `private static final float LINE_BASE = 0.8f;`, and `:451-462` says so in words:
"in every case `boxHeight - baselineY` came to 0.2 of the box … the space above a line is `(1 - LINE_BASE) * previousBox`
while the space from the box top to the baseline is `LINE_BASE * box`". My LO render agrees to 0.02 pt:
`261.5 + 0.8 × 0.65 = 262.02` measured **262.001**; the probe's `251.6 + 0.8 × 13.0 = 262.0` measured **262.001**.
In Google the same fraction holds: `(271.818 − 261.5) / 12.649 = 0.816`, `(261.918 − 251.6) / 13.0 = 0.794`.
The finding's own arithmetic (`FINDINGS/...-fixer.md:48-51`) says `261.5 + 13.0 = 274.5`; the committed base PDF
reads **271.818**, i.e. the stated model is 2.68 pt off, and `19.35 + 13.0 = 32.35` against a measured pitch of
**31.999**. The *deltas* (+9.82 / +21.82) do reproduce — the *model that produces them* does not.

**3. "Google ignores `exact` and lays its own 1.18 em box, independent of the declaration." — REFUTED by the probe's own PDF.**
The base lays 12.649 pt for a declared 0.65 pt (a floor, 1.15 em = `LINE_FACTOR`, `DocxWriter.java:246`).
The probe lays **13.000 pt** for a declared 13.000 pt — the declaration was *honoured*, 0.35 pt above the floor.
So the law is `max(declared, 1.15 em)`, not "Google ignores it". `GOOGLE_LINE_EM = 1.18f` (`:254`) was measured as a
*glyph box* on a 13 pt run of a different document (`:249-253`) and the comment says it "is only ever used to PREDICT
the overrun … it is never written into the XML". The patch writes it into the XML.

**4. `D = round(1.18·size·20) − 13` is the per-paragraph deficit. — UNPROVEN and, as a magnitude, wrong.**
The measured excess is `12.649 − 0.65 = 12.0 pt = 240 tw` (1.15 em), not 247 tw. It does not matter *for Google*
(see 5), it does matter for how far LibreOffice moves.

**5. "Subtracting D from `w:before` is a no-op on a renderer that honours `exact`." — REFUTED for the patch, TRUE for the probe.**
From `LINE_BASE`, the LO advance of a translated paragraph is
`(1−0.8)·Δ_prev + (before − Δ) + 0.8·(box + Δ) = pitch − 0.2Δ_prev… `, i.e. the payment cancels **only if the
preceding box also grew**. Where it did not — the page's first line, and every boundary between a translated and an
untranslated paragraph — the line moves **up 0.2Δ = 2.47 pt**.
Measured on the patch's own output: **282.001 → 279.601, a 2.40 pt lift**. Measured on the fold class: **whole page up 2.50 pt**.
The committed probe is LO-neutral to 0.000 pt **only because `make_probe.py`'s margin edit pays 0.8Δ (198 tw), not Δ**.
That is exactly the term the patch omits.

**6. "The page's first line is placed by `w:pgMar w:top` and takes the same translation." — PROVEN as a statement, NOT IMPLEMENTED by the patch.**
`foldTopGapIntoMargin` (`DocxWriter.java:3770-3801`) folds the first paragraph's `w:before` into `w:pgMar w:top`;
its regex is `w:before="([1-9]\d*)"` (`:3786`), so a first paragraph with `w:before="0"` — which is 415's — is not folded
and is not placed by the margin at all. `make_probe.py:36-38` edits the margin; `googleLineBox()` in the patch does not
mention `w:pgMar` anywhere (`PATCHES/22DEC-body-line-box-gated.patch:51-95`). Simulating the patch's Java on the base
control moves **exactly one paragraph** and leaves `w:pgMar w:top="5230"` untouched.

**7. `make_probe.py` "re-derives" the measured probe. — REFUTED.**
Re-running the committed script on the committed base control produces `w:pgMar w:top="4983"`, not the committed
`5032` (it uses `d = round(1.18·11·20) − 13 = 247`, `make_probe.py:33-38`). The two files differ, and the difference is
the 49 tw (2.45 pt) at the page top: my LO render of the script's output moves both lines **2.40 pt**, the committed
probe moves nothing. The artifact was not produced by the committed script.

**8. The probe uses one payment for one Δ. — REFUTED: it uses two.**
Margin −198 tw = 0.8Δ (`make_probe.py` would give −247); paragraph `w:before` −247 tw = 1.0Δ (`:44-47`). Both edits are
in the same file. The finding's prose (`:60-62`) states the rule as "subtract D … and from `w:pgMar w:top`", which is the
−247 form; the artifact is the −198 form.

**9. The measured 40/42 → 41/42 is attributable to the transform. — PARTLY. The geometric half is solid; the transferable half is not.**
`benchmarks/gverify/415_inline_images.json` stores `passed 41 / total 42 / failed ["18_displacement"]` with
`out_runs` dy 9.82 and 21.82 — the finding's "stored table" 41/42 and its dy figures are that record.
But that store has **no `54_image_dpi` key** (the check is live, `verify_google.py:2342/2364/2366`), so the stored 41/42
and the run's BASE 40/42 are *different 42s*; the within-run 40→41 is valid, the cross-reference in `:22` vs `:75` is not.
And the improvement on line 1 came from the **margin** edit, which the patch does not make.

**10. "The guard makes the switch unable to worsen a document by construction" (`:126`). — REFUTED.**
The guard (`beforeTw < dTw → leave it`, patch `:81`) is precisely what leaves 415's first paragraph (`w:before="0"`)
untouched, and precisely what creates the untranslated→translated boundary where LO moves 0.2Δ.
The engine's own measured failure mode for the sibling arm is in the tree: `linebox.py:120-128` — raising a box that
cannot be paid for took `script-devanagari-heavy-08` from 1.69 to 93.04.

**11. "LibreOffice is unchanged, 41/42 both arms." — UNPROVEN as geometry.**
No LO artifact is committed (`probes/22DEC-linebox/` holds two *Google* exports and two .docx; nothing from `soffice`).
`18_displacement`'s tolerance is `clamp(0.35·size, 1.5, 4.5)` = **3.85 pt at 11 pt**, tail factor 2 → **7.7 pt**
(`verify_google.py:6366-6368`, `:6405-6412`; the stored `worst_over_tolerance 5.67` = 21.82/3.85 confirms it).
A 2.4 pt move is 62 % of the tolerance and cannot flip a check. "41/42 both arms" is consistent with a real 2.4 pt move.

**12. The size used for the target is the line's size. — UNPROVEN, and the guards that would make it true are the ones the patch drops.**
`googleLineBox` takes the **first** `<w:sz>` in the paragraph (patch `:71-73`) with no `max()` and no text guard;
`linebox.py` takes `max(szs)` and requires `<w:t` (`linebox.py:97-107`, `:112`). In the 81 committed `.docx` files I
scanned: 2 856 hairline-exact paragraphs, **42 where first ≠ max `<w:sz>`** (e.g. `script-telugu-03.docx`, first 22,
max 25), **249 with no `<w:sz>` at all** (silently defaulted to 11 pt), **319 with no text** — the spacer/carrier
population `linebox.py:112-114` excludes on purpose.

**13. Google charges an exact box 1:1. — CONTRADICTED by a same-day committed finding on the same engine.**
`FINDINGS/GOOGLE-EXACT-LINEBOX-IS-2.29X-ITS-ASK-22DEC-fixer.md:12-14` measures, on `w:sz=2` carriers,
"`w:line="L" w:lineRule="exact"` is delivered by Google at **2.288 × L/20 pt** … linear through the origin to 0.1 %"
(`L 115→175` delivered +6.86; `L 115→415` delivered +34.33). My fit from the two probe PDFs gives the 1:1/floor law on
11 pt text. The two laws cannot both hold on one population, and the patch has no guard that separates them.

**14. The patch is inert when off. — PROVEN by inspection.** `git apply --check` clean; `googleLineBox` and
`p2w.googlelinebox` appear nowhere at HEAD; the call sits behind a system-property test (patch `:13`).

**15. "8 002 paragraphs in 164 of the 244 documents" and "243 of 244 identical". — NOT VERIFIABLE here.**
The corpus (`/scratch/work/p2w/out/…`) is not in the repository; only 81 probe `.docx` exist. I did not reproduce either count.

---

## (b) The single most likely way this makes a document worse in Google

**Not a per-line overshoot: a per-line overshoot is arithmetically impossible here, and that is the one part of the
claim that survives.** If Google lays `max(declared, 1.15 em)`, the change in a translated line's advance is
`−Δ + (target − floor) = 0.65 − floor`, i.e. exactly the floor error it is supposed to remove, **for any target ≥ the
floor**. So the constant being 1.18 instead of 1.15 costs nothing in Google; the transform either corrects exactly or
under-corrects. I could not construct a Google overshoot from the 1:1 law.

**The way it gets worse is the population where the 1:1 law is the wrong one.** On any paragraph where Google charges
the declared exact box as a *multiple* — the law `FINDINGS/GOOGLE-EXACT-LINEBOX-IS-2.29X-ITS-ASK-22DEC-fixer.md:12-14`
measured at 2.288× on the carrier population — growing the box from 13 tw to 260 tw does not add 12.35 pt of advance,
it adds `2.288 × 13.0 = 29.74 pt`, while the payment is only 12.35 pt. The line moves **down ~15.9 pt**, three times
past the 7.7 pt tail cap, and it takes everything after it with it because every one of those lines is placed by its
own `w:before` on a page whose height budget was already decided.
Mechanism: the patch's size lookup (`first <w:sz>`, no text guard, no `max()`) is what lets a carrier/spacer paragraph
into the arm at a text-sized target; `linebox.py`'s `TEXT_RE`/`max(szs)` guards exist for exactly this population and
are measured, not stylistic (`linebox.py:112-128`).

**The harm I can prove outright is in LibreOffice, and the pipeline scores all 244 documents there:** 2.40 pt up on
every translated line that follows an untranslated one (measured), 2.50 pt up on a whole single-page document with a
top gap (measured) — and invisible to the instrument, whose tolerance is 3.85 pt at 11 pt. The finding's central
safety claim ("a renderer that honours `exact` does not move at all") is false for the patch as written, and the probe
was LO-neutral only because of the margin edit the patch does not carry.

---

## (c) Is "baseline sits at the box foot" consistent with the cell-branch arithmetic? — No.

`DocxWriter.java:463`
```
    private static final float LINE_BASE = 0.8f;
```
`DocxWriter.java:10390-10394` (the "A ROW GOOGLE WOULD GROW GETS THE BOX GOOGLE ITSELF LAYS" block, opening at `:10378`):
```
                // Declaring the box AS Google's box makes the two renderers agree by
                // construction: LibreOffice honours the exact box (1.18 em), Google lays its own
                // (1.18 em), both lay before + 1.18 em. w:before gives up 0.8 of the difference
                // and the box carries it, so before + LINE_BASE * box is unchanged and the page's
                // own baseline does not move in LibreOffice; …
```
`DocxWriter.java:10419-10426`:
```
                    int googleBoxTw = (int) Math.max(1L,
                            Math.round(GOOGLE_LINE_EM * cellSz * TWIPS_PER_PT));
                    if (googleBoxTw > cellBoxTw && googleBoxTw <= rowLineTw
                            && cellBeforeTw + googleBoxTw > rowHeightTw) {
                        int shift = Math.round(LINE_BASE * (googleBoxTw - cellBoxTw));
                        int roomTw = Math.max(0, rowHeightTw - googleBoxTw);
                        cellBeforeTw = Math.max(0, Math.min(cellBeforeTw - shift, roomTw));
```
and `:10403-10405` states the reason the full payment is wrong:
```
                // Shrinking w:before ALONE (before = trHeight - 1.18 em, box left at the hairline)
                // closes the first three and makes 363_warranty_card THREE pages, because it moves
                // the baseline up by what it takes out of before; the box has to carry it.
```
The cell branch pays **`LINE_BASE × (googleBoxTw − cellBoxTw)` = 0.8Δ**, because the invariant it protects is
`before + LINE_BASE·box`, not `before + box`. The patch pays **Δ**. That is the same 0.2Δ the cell branch was written
to avoid — and my LO render confirms 0.8 is the real fraction (`262.001 = 261.5 + 0.8 × 0.65`).
`GOOGLE_LINE_EM = 1.18f` (`:254`) is used in the cell branch only to *declare* a box equal to what Google lays, and its
doc comment (`:249-253`) says it "is only ever used to PREDICT the overrun … it is never written into the XML" — a
constraint the patch breaks.

So: the claim's "box foot" premise contradicts the engine's own measured constant, its own cell-branch payment, and the
renders. The probe's numbers come out right because two errors cancel — the page-top payment is 0.8Δ (correct for a
first line) while the paragraph payment is 1.0Δ (correct only when the previous box also grew), and Google's floor is
12.649 not 12.98.

---

## (d) Verdict

**Not safe to land after a corpus pass — the corpus pass would measure a transform that is not the one measured, and
the patch does not reproduce its own headline evidence.**

On the one document that was measured, the patch's own output leaves line 1 at **+9.82 pt** in Google (the guard skips
`w:before="0"`, and `foldTopGapIntoMargin` does not fire on a zero gap), so both runs stay at +9.82:
`n_out == len(ds)` → the "every run out" clause fires, and `9.82 / 3.85 = 2.55 > 2.0` → the tail clause fires.
Predicted result: **40/42, unchanged** — the 41/42 belongs to the margin edit (`make_probe.py:36-38`) that the patch omits.

What it needs before a corpus pass is worth anything:

1. **The page top.** Either implement the `w:pgMar w:top` payment at **0.8D** (what the committed artifact actually did,
   and what `foldTopGapIntoMargin` at `:3770` will otherwise re-fold wrongly), or exclude page-first paragraphs from the
   box change entirely. As written, the arm cannot clear `18_displacement`'s "every run out" clause on the class of
   document it was built from.
2. **The payment must be `LINE_BASE`-aware**, per `:10423`: pay Δ only where the preceding box also grew; pay 0.8Δ
   where it did not. Otherwise every translated/untranslated boundary moves 2.4 pt in LO — measured, and under the
   check's 3.85 pt floor, so the corpus pass will not see it.
3. **Guards from `linebox.py`, not fewer.** `max(<w:sz>)`, require `<w:t`, and no default-to-11-pt: 249 of 2 856 hairline
   paragraphs in the committed `.docx` carry no `<w:sz>`, 42 carry first ≠ max, 319 carry no text.
4. **Reconcile the constant with the same-day finding.** `1.18 em` (this finding), `1.15 em` (`linebox.py:80-83`, and my
   fit), `2.288 × L/20` (`GOOGLE-EXACT-LINEBOX-IS-2.29X-ITS-ASK-22DEC-fixer.md:12-14`) are three laws on one construct;
   the patch's safety depends on which population each governs.
5. **Fix the artifact before it is used as the reference:** `make_probe.py` does not reproduce `415_probe_linebox.docx`
   and its output moves LibreOffice 2.40 pt, i.e. it contradicts the "pure translation" it is the code for.

Also worth landing first, since it already exists and is dormant: `linebox.py` at HEAD is the same arm with the
stricter guards, `P2W_LINEBOX=1`, and its tier-2 margin handling documented but **not implemented** (`transform()`
never increments `debt`; `linebox.py:158-176`). A Java post-pass that duplicates it with weaker guards splits one arm
into two implementations that will disagree.

---

## Open questions (things only the repo's own corpus or the owner can settle)

1. **The corpus is not in the repository.** The 8 002-paragraph / 164-document count, the "243 of 244 identical"
   content check, and any corpus-wide behaviour of the patch are not verifiable from the committed tree. I could not
   reproduce them.
2. **The LO leg has no artifact.** `probes/22DEC-linebox/` contains two Google exports and no `soffice` output, so the
   "LO 41/42 both arms" row cannot be re-scored; I could only measure geometry myself (and geometry says the probe is
   neutral and the patch is not).
3. **Which law governs the no-text carrier population** (1:1 vs 2.288×) is not settled by any committed artifact I
   found; the two 22 Dec findings contradict each other and neither is scoped to exclude the other's population.
4. **`-Dp2w.googlelinebox=1` was never run over anything.** The finding reports only the OFF path
   ("document.xml identical to the stored verdict: 243 of 244"). There is no committed measurement of the ON path's
   output on any document — the debug counter (`GOOGLELINEBOX moved=…`, patch `:91-93`) has no recorded value.
