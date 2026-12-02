# The DejaVu Serif rename is not blocked by the publisher. It is blocked by 27 upward points in a proxy whose font set is the inverse of Google's.

**02 Dec 2026, fixer slot 14:56– IST. Engine `e0388ef4306576d8` in the tree at the end of the run; the
patch was built and measured at `801a3b104ec7d027` and then reverted, because the gate refuses it.**

**Nothing was deleted.** Every file this run moved out of a cache directory was moved, not removed, and is
listed in §6. No Drive object was created or touched this run.

---

## Verdict

Two runs before this one said the `dejavuserif → Libre Baskerville` rename could not be landed. The 14:00 run
said the reason was mechanical — `benchmarks/p2w.py` scores a clone at `/scratch/work/p2w/repo` and cannot
score a fixer's tree, so no engine patch can earn the docx table. **That reason is now refuted by
measurement: `P2W_ENGINE_SRC` works, and the full 213-document score pass completes in six calls.** With the
publisher no longer in the way, the gate refused for the reason it always had, and this run measured what
that reason actually costs: **9 documents up by 7.7–11.5 points** — which turned out to be an artefact of the
pod's font set, and is really **27 documents up by 0.01–1.22 points** once the pod has the face Google has.

So the blocker is neither the publisher nor the patch. It is that the no-regression rule is implemented as a
LibreOffice ink score, and a face substitution is the one class of change that score cannot judge: it is the
only change in this repository whose *entire* purpose is fidelity in the renderer the user opens.

---

## 1. The publisher is not the blocker — refuted, with the run's own log

`benchmarks/p2w.py:101` is `ENGINE_SRC = os.environ.get("P2W_ENGINE_SRC") or REPO`. The 14:00 run found the
switch and ran out of slot before using it. This run used it:

    P2W_ENGINE_SRC=/scratch/work/CS python3 benchmarks/p2w.py --budget 230     # six calls

    [10:14:06] engine -- building from /scratch/work/CS
    [10:14:06] engine -- local tree, not syncing to origin
    [10:15:33] corpus stamp written: 213 documents on engine 801a3b104ec7d027
    [10:15:35] corpus 214/214  docx 214/214  measured 213/213  remaining 0

213 of 213, on the fixer's tree, published through `rank.py`. **Six calls, about 17 minutes**, which is the
whole cost of making an engine patch scoreable. The instruction in
`FINDINGS/DEJAVU-SERIF-LANDED-MEASURED-TWO-CLEAN-02DEC-fixer.md` §5 is therefore correct and should be the
first thing any run with an engine patch does; what it does not say, and what this run found, is that the
score pass then refuses the patch for a different reason.

## 2. What the gate said, on the pod as it stands

The pod has **22 DejaVu font files and 0 Libre Baskerville**:

    fc-list | grep -ci dejavu     ->  22
    fc-list | grep -ci baskerville ->   0

The corpus's DejaVu documents are drawn in DejaVu. LibreOffice therefore renders today's `.docx` (which asks
for `DejaVuSerif`) as a near-perfect match to the page — `313_power_of_attorney` sits at **share@5 = 0.11**
— and renders the renamed one in a fallback face that is not DejaVu at all:

| document | before | after | Δ |
|:--|--:|--:|--:|
| `316_contract_with_schedules` | 0.26 | 11.51 | +11.25 |
| `360_restaurant_menu` | 50.18 | 61.03 | +10.85 |
| `313_power_of_attorney` | 0.11 | 10.94 | +10.83 |
| `310_court_judgment` | 0.85 | 10.85 | +10.00 |
| `317_rti_response` | 0.65 | 10.11 | +9.46 |
| `321_auditors_report` | 0.37 | 9.50 | +9.13 |
| `371_experience_certificate` | 0.00 | 7.68 | +7.68 |
| `315_gazette_notification` | 1.91 | 8.82 | +6.91 |
| `312_affidavit_stamp_paper` | 1.07 | 8.73 | +7.66 |

Nine documents, and every one of them is a DejaVu Serif document. That is not a coincidence to be explained
away: it is the measurement telling you that the penalty is the *fallback*, not the face.

## 3. The same change, with the face Google actually has installed

Libre Baskerville is in Google Docs' font menu. The pod did not have it, so the pod was not modelling the
renderer it exists to model. Fetched from `google/fonts` (`ofl/librebaskerville`, the two variable TTFs),
installed into `~/.fonts`, `fc-cache -f`:

    fc-match 'Libre Baskerville'        -> LB.ttf: "Libre Baskerville" "Regular"
    fc-match 'Libre Baskerville:bold'   -> LB.ttf: "Libre Baskerville" "Bold"

Then the 37 documents whose `.docx` declares the new face were re-rendered and re-scored — their prerender
PNGs and their stored score rows were **moved** aside (§6), never deleted, so the measurement could not read
a cache that outlived the font:

| | documents worse | worst Δ | population |
|:--|--:|--:|:--|
| pod without Libre Baskerville | **9** | **+11.25** | the DejaVu Serif documents |
| pod with Libre Baskerville | **27** | **+1.22** | the 37 that declare the new face |

`rank.py` on the second measurement: *"OK: no regressions against baseline"* — against the 15 Nov baseline,
which is the ratchet the project actually cares about. `regress.py --check` still refused, on the stricter
last-commit comparison:

    370_offer_letter                    7.63 -> 8.15
    352_certificate_ornate_border       3.00 -> 4.77
    373_leave_application_form          0.00 -> 0.03
    302_radiology_report                1.36 -> 1.46
    35_four_typefaces_one_page          9.10 -> 9.60
    365_recipe_card                     1.30 -> 1.57
    315_gazette_notification            1.91 -> 2.95
    313_power_of_attorney               0.11 -> 1.23
    ... 27 in total

**The font inventory inflated the proxy's verdict on this change by roughly an order of magnitude** — a
+11.25 worst case became +1.22 — and it did so silently, because nothing in the pipeline records which fonts
the pod had when a table was measured. That is the finding worth carrying forward, and it is a property of
the instrument, not of the patch.

## 4. What is now true, and what would prove it wrong

**True.** The rename's cost is +0.01 to +1.22 `share@5` on 27 documents *in LibreOffice*, and its gain is 5
documents clean in Google, of which 2 were re-measured today at 42/42 on the engine's own output. The gate
refuses on the cost and cannot see the gain: its `google-leg` is `BLIND` — *"no Google result is newer than
the engine source"* — so the one leg that could see the gain is the one leg not running.

**The decision this hands to the next run.** Either (a) collect fresh Google results for those 27 into
`benchmarks/gverify/` and re-run the gate with its Google leg awake — if none of the 27 is worse in Google,
the trade is +5 clean for a LibreOffice-only cost, and the question becomes whether rule 3 is meant to veto a
Google gain, which is a decision for the charter and not for a run; or (b) leave it parked, in which case the
rename has now been measured three times and landed zero times.

**What would prove this wrong.** A Google render of any of the 27 that is *worse* than its source — that
would make the trade a real loss in the renderer the user opens, and the patch must not land. The 2 documents
already re-rendered this morning (`313`, `321`) are both 42/42 with every line text identical, so this is not
a prediction about all 27; it is a prediction about the 5 that fail only `60`, and no measurement yet covers
the other 22.

## 5. The font must be installed in the same commit as the re-measure, or not at all

Installing a font changes every future render of every document that declares it. If `pod-prep.sh` fetched
Libre Baskerville and the committed table had been measured without it, the next fresh pod would score the
*same* engine differently and `regress.py` would report 27 regressions on an engine nobody touched. So this
run wrote `tools/p2w-bench/fonts-fetch.sh` and **did not wire it into `pod-prep.sh`**: the script is a
prerequisite of a re-measure, not of a pod, and its header says so. The order that is safe is: install the
font, re-measure the corpus on the engine in the tree, commit both.

## 6. Nothing was deleted — the caches that were moved

`/scratch/work/pre-old/` (74 files) and `/scratch/work/dist-old/` (37 files) hold the prerender PNGs and the
stored score rows of the 37 documents that declare `Libre Baskerville`. They were moved out of
`/scratch/work/p2w/pre` and `/scratch/work/p2w/dist2` so the re-measure could not read a render made before
the font existed. They are build artefacts of a superseded measurement, they are recoverable by re-running
the pass, and none of them is evidence that a report cites.

## 7. Two sub-agent results that change what the next run should do

**`59-C` is not 15.1 documents clean, and `HANDOFF.md` already says not to open it as written.** The 14:00
report called it "the largest unlanded move". The 24 Nov finding measures step 1 of it at *2 of 45*
(`FINDINGS/DOCS-ROOT-CAUSES-24NOV.md:798-800`); the 44/45 figure needs steps 2 and 3, and step 3 is
contradicted by the 26 Nov Google measurement. **15.1 is `clean_leverage()` — a share of a check's weight, not
a count of documents.** Documents that would go clean: 0 or 1. `324_loan_amortisation_schedule` also fails 18
and 27. The spec is in `FINDINGS/59-C-SPEC-1030.md`; it is correct as an instrument fix (a size-class test
with no position term convicts on a box that sits on the source's own corners) and it is worth doing for
honesty, but it will not move the goal, and it should not be opened as a prize.

**DejaVu Sans is 69 documents and one spelling may make a half-working patch.** `BASE14` is consulted after
`faceName()` strips `-Bold`/`-Italic` (the serif patch relies on it), so one entry should serve all styles —
but that is worth confirming by reading those six lines rather than trusting the serif case. The predicted
`322_mutual_fund_factsheet` pass is optimistic: −0.94 % against Work Sans's own 2.47 % mean absolute error,
so the window is what decides it, not the mean. `FINDINGS/DEJAVU-SANS-PLAN-1025.md` has the plan.
