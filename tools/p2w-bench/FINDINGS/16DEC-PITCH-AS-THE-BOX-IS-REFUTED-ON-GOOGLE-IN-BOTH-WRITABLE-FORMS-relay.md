# 16 DEC (relay, 09:20-10:05 IST) — THE PITCH-AS-THE-BOX RULE IS REFUTED ON GOOGLE, IN BOTH FORMS IT CAN BE WRITTEN

**Run:** relay fixer, claim `9d7d04d18`, engine in tree `7cef7b3b4a2da27c`, 244 of 244 documents.
Every number below was produced in THIS run. Stage A: Google refused 9 of 244, LibreOffice refused
0 of 244.

**The headline, in one table. All four rows measured on Google Docs in this run, in this Drive
session, with the HEAD control uploaded beside the arms.**

| build | `041122-Account_Opening_Form` | `Account_Opening_Form_Fillable_filled` | verdict |
|---|---:|---:|---|
| source PDF | 9 | 9 | — |
| **HEAD control** (`w:line="240" w:lineRule="auto"`) | **12** | **12** | reproduces the store exactly |
| `-Dp2w.pitchfromsource=1` — pitch as the box, `w:lineRule="exact"` | **21** | **21** | **REFUTED**, 9 pages worse |
| `-Dp2w.pitchfromsource=auto` — pitch as the box, `w:lineRule="auto"` | **14** | **14** | **REFUTED**, 2 pages worse |

**What this settles.** `16DEC-THE-PITCH-IS-240-AND-THE-SOURCE-SAYS-OTHERWISE` built its rule on the
inference, quoted from the writer's own note at `spacingTw`, that *"Google Docs reads `w:line` as
TWIPS whatever `w:lineRule` says"*. That inference is **wrong**, and the finding said exactly what
would settle it: *"one Drive round trip of the arm on `041122` — if it lands at 9 the inference is
right; if it lands near 4 the twips reading is wrong."* It landed at **21**, and the same twips
under `auto` landed at **14**. Neither is 9 and neither is 4. Google's page count is **monotonically
inverse** in the declared `w:line` here: 180 tw → 21 pages (`exact`) and 14 pages (`auto`), 240 tw →
12 pages. A twips reading predicts the opposite ordering, and so does a multiple reading. Writing a
smaller box makes the Google page *taller*.

**So the rule is not aimed at the wrong reader — there is no reader that this construct helps.**
Every form of "put the pitch in `w:line`" costs Google pages on the two documents it was designed
for, and the second form also holds LibreOffice at 9/9 while the first breaks it (below). The
thread that `eb0373a14`, `d80ac6306` and the previous relay were all carrying is **closed by
measurement**, not by argument.

## 1. The exact bytes and the exact commands

The patch is `FINDINGS/16DEC-PITCHFROMSOURCE-BEHIND-A-PROPERTY-NOT-LANDED-agent.patch`, applied
clean to `DocxWriter.java` (`git apply --check` passed), built with
`bash tools/p2w-bench/build-engine.sh` (7 s).

```
P2W_PROPS: -Dp2w.pitchfromsource=1     ->  w:line="<pitch>" w:lineRule="exact" w:before="0"
P2W_PROPS: -Dp2w.pitchfromsource=auto  ->  w:line="<pitch>" w:lineRule="auto"  w:before="0"
```

The `auto` value was added in this run (one line, `pfs` selects the rule) so that the **value** and
the **rule** are separated by one keyword: the two arms write identical twips and differ only in
`w:lineRule`. Without that arm the 21 could not be attributed.

Byte proof that the builds differ as intended, on `041122`:

```
HEAD       word/document.xml:  306 x 'w:line="240" w:lineRule="auto"'
arm-exact  word/document.xml:    0 x 'w:line="240" w:lineRule="auto"',  55 x 'w:line="180" w:lineRule="exact"'
arm-auto   word/document.xml:   55 x 'w:line="180" w:lineRule="auto"'
```

Google, one Drive session, HEAD control uploaded beside each arm:

```
python3 tools/p2w-bench/gpage-local.py --keys /scratch/work/keys.json
relay_arm041122_a      21   lastpage_ink_bottom=758.7pt
relay_armFillable_a    21   lastpage_ink_bottom=758.7pt
relay_head041122_a     12   lastpage_ink_bottom=11.2pt
relay_headFillable_a   12   lastpage_ink_bottom=11.2pt

python3 tools/p2w-bench/gpage-local.py --keys /scratch/work/keys2.json
relay_auto041122_a     14   lastpage_ink_bottom=758.7pt
relay_autoFillable_a   14   lastpage_ink_bottom=758.7pt
```

**The HEAD control is what makes these numbers usable.** It reproduces the store's own 12 for both
documents on the same engine in the same session, so the 21 and the 14 are the arms and not the
instrument. `lastpage_ink_bottom=11.2pt` on the HEAD control is the one footer line that makes the
12th page; `758.7pt` on the arms is a **full page of real content**, so the surplus is not a stray
empty sheet — the flow genuinely runs on.

## 2. LibreOffice, both arms, both documents

```
soffice --headless --convert-to pdf --outdir pdf *.docx
```

| document | source | HEAD | arm `exact` | arm `auto` |
|---|---:|---:|---:|---:|
| `041122-Account_Opening_Form` | 9 | 9 | **9** | **9** |
| `Account_Opening_Form_Fillable_filled` | 9 | 9 | **10** | **9** |

The `exact` form makes `Fillable_filled` a **new LibreOffice page-count refusal** (9 → 10) — a
document that is clean today. The `auto` form holds both at 9. **The previous finding measured the
`exact` form's LibreOffice counts on `041122` and `Prakashan` only, and `Prakashan` is the document
the form does nothing for; `Fillable_filled` is the one it breaks, and it was not measured.** That
is a second, independent reason the `exact` form cannot land, and it is visible without Google.

## 3. Why the pages get taller, from the declared bytes

`sum(w:before + w:line)` per page of `041122`, read out of `word/document.xml` and split on the
engine's own `<w:br w:type="page"/>` carrier:

```
HEAD       pages=9 sums=[31402, 19078, 17432, 21191, 18511, 18241, 15958, 42612, 31869] paras=[247, 82, 161,  97,  92,  77, 105, 208, 204]
arm-exact  pages=9 sums=[31362, 19344, 17554, 21464, 16729, 16717, 15958, 42614, 31925] paras=[246, 82, 283,  98,  92,  77, 105, 208, 260]
arm-auto   pages=9 sums=[31362, 19344, 17554, 21464, 16729, 16717, 15958, 42614, 31925] paras=[246, 82, 283,  98,  92,  77, 105, 208, 260]
```

**The arm lowers the declared height on exactly the pages it was built for** — page 5 `18511 →
16729` tw (925.5 pt → 836.4 pt, the number the previous finding reports) and page 6 `18241 →
16717`. And Google still gives it 21 pages instead of 12. So the declared twips sum is not what
Google is charging; the paragraph **count** on page 3 goes `161 → 283` and on page 9 `204 → 260`,
because the page breaks move when the written heights move. More paragraphs is more line boxes to
Google, and on this document that outweighs the 231 pt the pitch saves on page 5. **A construct that
shortens the declared page can lengthen the Google render**, which is the single most useful thing
this run learned and the reason the pixel leg could never have predicted it.

## 4. What is NOT claimed

* Nothing was committed to the engine. `git status app/` is clean; the tree is `7cef7b3b4a2da27c`,
  the engine every number above was measured against.
* The corpus pixel leg (`score-slice.py`) was **not** run. It did not need to be: the arm is refused
  on the primary renderer and on a LibreOffice page count, both of which outrank it. A 43-minute
  pass on a construct that adds 9 Google pages is 43 minutes spent to learn nothing.
* The 1 pt type in `041122` (`1445/1445 w:sz="2"`) is still undiagnosed to a line. It is untouched.

## 5. What the next run should do with this

1. **Delete the "Google reads `w:line` as twips whatever `w:lineRule` says" note from the reasoning
   of every future arm.** It is refuted at 21 pages and again at 14. Any rule whose only argument is
   that sentence is dead on arrival. The note itself is in `DocxWriter.spacingTw`'s comment; it is a
   comment and it costs nothing to leave, but nothing may be built on it again.
2. **Do not re-propose the pitch-as-the-box rule in any form.** Both forms are measured.
3. The remaining live arms against the nine are A1 (anchor-only carriers, `eq-matrix-05`, 531 pt
   deficit) and A2 (the absolute-gap cap, `330_cad_drawing_sheet`, dose 1900 tw) in
   `UNTRIED-ARMS-VS-THE-NINE-REFUSALS-16DEC-agent.md`. Nothing in this finding touches either.
4. **A2's LibreOffice leg must be measured on `330` before it is believed.** The lesson of §2 above
   is that the document an arm is not aimed at is the one it breaks, and both previous arms skipped
   that document.

---

## 6. Added after the fact: the mechanism, measured from Google's own PDFs

Two agents ran on this result in the same slot. Both findings are in this directory and both are
measured, not argued.

**`FINDING-GOOGLE-LINE-ADVANCE-MECHANISM-16DEC-agent.md`** read the three PDFs Google exported and
measured the baseline pitch it actually laid:

| build | `w:line` / rule | pages | modal baseline gap | ÷ em | verdict |
|---|---|---:|---:|---:|---|
| HEAD | 240 / `auto` | 12 | 2.70 pt | **1.20×** | — |
| arm `auto` | 180 / `auto` | 14 | 2.08 pt | **0.92×** | the twips change **was** honoured proportionally |
| arm `exact` | 180 / `exact` | 21 | 20.81 pt | **9.25×** | the value applied as an **em multiple**, 7.5× HEAD |

So the truth is narrower than either of the two readings the repository has been arguing about:

* **`w:line` under `auto` is a proportional lever on Google** — the advance is
  `(w:line / 240) × 1.2 × em`, so 180 correctly gave 0.92 em and 240 gives 1.20 em. It is neither
  twips nor a bare multiple; it is a multiple scaled by `w:line / 240`.
* **`w:line` under `exact` is not usable at any value.** Google takes the number as a font-size
  multiple: 180 → 9.00 em → 20.25 pt a line. That alone is the 21 pages, and it means no arm may
  write `lineRule="exact"` on a flow paragraph again.
* The 14 pages are **not** a pitch failure: the pitch fell as intended and matched blocks sat within
  ±3 % of HEAD, but two extra sheets arrived from page-break effects (two blank sheets instead of
  one, a 29.9 pt heading-to-body gap on p7 against 5.5 pt at HEAD, and a 259-character tail splitting
  across p13 and p14). **A construct that lowers the pitch can still add a sheet** — which is the
  same lesson as §3 from the other direction, and the reason the pixel leg could never have
  predicted this.

**`FINDING-A2-ABSOLUTE-GAP-CAP-16DEC-agent.md`** built the other live arm (the absolute-gap cap) and
refuted it by its own criterion: the gate holds (244 of 244 byte-identical with the property off),
2 of 244 change with it on, and **`330_cad_drawing_sheet` is byte-identical** — its `w:before="2015"`
is the *table writer's spacer paragraph* (`spacerTw = 2880` split 70/30 at `DocxWriter.java:8744`),
and the flow ledger reads 3,798 tw of room against a 2,880 tw spacer, so `min(gap, room − lineTw)`
cannot fire on a gap the ledger says fits.

**What is left of Stage A after this slot.** Eight of the nine refusals have now had an arm refuted
against them, several twice. The two live leads are A1 (anchor-only carriers on `eq-matrix-05`, the
531 pt deficit) and the newly-measured fact that `w:line` under `auto` is proportional — which is a
lever for a *scoped* rewrite, not a document-wide one.
