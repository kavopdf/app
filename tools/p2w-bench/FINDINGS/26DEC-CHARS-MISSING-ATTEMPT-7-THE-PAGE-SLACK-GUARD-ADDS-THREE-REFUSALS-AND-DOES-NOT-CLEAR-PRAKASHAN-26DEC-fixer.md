# 26 DEC — `defect-group-big:chars-missing` attempt 7/10: the page-slack guard on the hoist adds three Google page-count refusals and does not clear Prakashan

26 Dec 2026, fixer (15:56 IST slot). Stage B, frozen row `defect-group-big:chars-missing`
(6/10 -> 7/10). Engine at HEAD `86cd59adce42ed88`; the arm's engine `4e055ca1eb8e10d9`.

## The arm

Attempt 6 left two named blockers, each with its own owner:

1. the Google page-count refusal `Prakashan_Print_Fidelity_Handbook` (11 pages for 10) —
   `FINDINGS/26DEC-hoist-inplace-refusal-discriminator-agent.md` measured the separator:
   Prakashan ends **+975 tw (+48.8 pt) over its sheet on page 10**, next worst of the other 31 is
   **+6 tw**;
2. seven documents losing `26_text_overlap` / `23_line_pitch`.

This attempt spent the **first** blocker's named arm — a page-slack guard — on top of the attempt-6
arm, reconstructed from prose (no patch file was saved):

* `FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch` (6 hunks, `git apply` clean at HEAD);
* attempt 4: `Ctx.inStamp`, set around `stampBox()`'s own `anchorShape()` call, and `&& !ctx.inStamp`
  on the hoist gate;
* attempt 5: `flushHoist` inside the `pageBody` block loop before `emitBlock` under
  `blockTop(block) >= 0f && hoistTopY(ctx) < blockTop(block) && hoistTopY(ctx) >= flowTopPt(ctx)`,
  the `hoistTopY` helper (`b.y - LINE_BASE * b.size`), and `&& !ctx.inHoist` on both
  `ZERO_GAP_ANCHOR` conditions (`flowRow`, `flowFromBox`);
* attempt 6: `hoistRuns(inner, size, b)` — one `PdfToWord.Run` per `<w:r>` the box carries, with the
  box's own `w:rFonts/@w:ascii`, `<w:b/>`, `<w:i/>`, `w:color/@w:val`, `w:sz/@w:val`, and the old
  synthetic run kept as the fallback;
* **attempt 7 (the new change)**: the page-slack guard in `hoistTxbx()`, after the box's own
  `beforeTw`/`lineTw` are read:

      if (ctx.budgetTw > 0 && ctx.flowTw + beforeTw + lineTw > ctx.budgetTw) return false;

  a hoisted line the page has no flow room for leaves the box a box (the anchored `wps:txbx`).

Built (`build-engine.sh`, engine `4e055ca1eb8e10d9`), corpus converted 244/244 (3.8 min),
`corpus-changed.py --record`: **34 of 244** `word/document.xml` moved — attempt 6's 32, plus
`350_question_paper` and `text-held-twice-shadow-text` (both carry 0 `w:txbxContent`, so the hoist
cannot be what moved them: they are the colour-5 landing, whose manifest had not been rotated; that
bookkeeping is fixed in this commit).

## Measured, Google (primary), all 34 moved documents

release `p2w-hoist-slack-26dec`, `gcheck.py --suffix sl26a` (12), `sl26b` (12), `sl26c` (10) —
**31 of 34 scored, 3 refused**.

**GAINED a check — 27 documents** (against the HEAD store):

    20_numbered_list_separate_column_txtpos   36 -> 42/42  CLEAN
    322_mutual_fund_factsheet                 35 -> 45
    323_credit_card_statement                 36 -> 45
    academic-paper-ieee-2col-abstract         38 -> 42
    legal-pleading-us-02                      39 -> 41
    newspaper-2col-fullwidth-headline         39 -> 41
    69_two_col_legal_numbered_clauses         31 -> 36
    65_two_col_full_width_figure_caption      34 -> 37
    80_gstin_pan_cin_ifsc_table               35 -> 38
    policy-2col-spanning-section-heading      32 -> 36
    gst-invoice-horizontal-rules-only         32 -> 36
    311_fir_police_form                       42 -> 45
    318_court_summons_form                    40 -> 42
    353_admit_card                            42 -> 44
    371_experience_certificate                36 -> 39
    66_two_col_footnotes_bottom               35 -> 36
    400_comic_page_speech_bubbles             35 -> 36
    331_pid_diagram                           33 -> 35
    041122-Account_Opening_Form               26 -> 28
    305_vaccination_certificate               39 -> 40
    312_affidavit_stamp_paper                 37 -> 38
    352_certificate_ornate_border             37 -> 38
    05_round_company_seal_curved_text         37 -> 38
    admit-card                                42 -> 43
    eq-inline-01                              32 -> 33
    legal-lineno-table-04                     39 -> 40
    Account_Opening_Form_Fillable_filled      24 -> 26

**LOST a check — 2 documents:** `60_page_border` 39 -> 38, `eq-matrix-05` 31 -> 30.

**PAGE-COUNT REFUSED — 3 documents (the blocker):**

    330_cad_drawing_sheet                    43/47  -> 2 pages for 1
    Prakashan_Print_Fidelity_Handbook        29/47  -> 11 pages for 10
    magazine-2col-pullquote-spanning         33/42  -> 1 page refused

Unchanged: `350_question_paper` 39/42, `text-held-twice-shadow-text` 43/47.

Google refusals **0 -> 3**. Refused outright, reverted.

## What it proves

1. **The page-slack guard does not clear Prakashan.** It is still 11 pages for 10. The guard tests
   `ctx.flowTw` at the moment the box is drawn, which is not the page's final flow — the +975 tw
   overrun the agent measured is the residual after the clamp, and a per-line test at hoist time
   never sees it.
2. **Withholding a hoist on a page that already has hoists is worse than either extreme.** `330` and
   `magazine` are fine hoisted (attempt 6: 330 43 -> 45, magazine 33 -> 38) and fine at HEAD; only
   the partially-hoisted page refuses. So the page-slack lever is closed, and the hoist cannot be
   scoped by page budget.
3. The attempt-6 arm reconstruction reproduces: 27 documents gained (more than attempt 6's 18
   because the guard withheld hoists on 12 documents attempt 6 left hoisted).

## State after the revert

`DocxWriter.java` back to HEAD, engine rebuilt at `86cd59adce42ed88`, corpus reconverted 244/244,
the 34 Google records restored from HEAD (`git checkout benchmarks/`), `gverify.py --report`:
google clean 28 of 244, libreoffice clean 75 of 244, refused 0 of 244 both gates. Snapshot: 10 of
68 frozen rows still open. Row `defect-group-big:chars-missing`, **attempt 7/10**, outcome
`reverted`.

## What is left

The second blocker (the 7 overlap/pitch losses) has no per-document discriminator — a read-only
agent measured 20 candidate properties over the 17 documents and found 0 exact separators
(`/scratch/input/26DEC-hoist-loss-discriminator-agent.md`, verdict "No"). The next arm is a
per-line placement test inside the flush (`flowFromBox`'s `ZERO_GAP_ANCHOR` branch, next to the
`thisBoxBottom <= prevBoxTop` test) — a construct, not a dose.

## Also landed in this commit (bookkeeping, no engine change)

`benchmarks/DOCX-HASHES.json` was never rotated after the colour attempt-5 landing: 5 documents
(041122, 305_vaccination_certificate, 350_question_paper, Account_Opening_Form_Fillable_filled,
text-held-twice-shadow-text) read as "changed" against the manifest while all 5 already carry a
current Google verdict on the bytes this tree emits (`docxml` match verified). `corpus-changed.py
--record` rotated the manifest; `--list` is now 0. Without it the next arm would have paid for five
Google measurements that cannot produce a different verdict.

---

## CORRECTION (same slot, after a second agent read and a rebuild)

A second read-only agent rebuilt the same prose recipe and reported that the page-slack guard
withholds **nothing** on `330_cad_drawing_sheet` (0 of 10 offers) or `magazine-2col-pullquote-spanning`
(0 of 74 offers) — `FINDINGS/26DEC-hoist-pageslack-refusal-agent.md`. I rebuilt this arm again and
reproduced that: **0 `SLACK skip` lines** on both documents, the guard's own operand reading
11650 tw against a 11904 tw budget on 330 (254 tw slack) and 15796 against 16836 on magazine, and
the rebuild reproduces the refused docxml `00179ac9...` for 330.

So the headline claim of this finding is too strong and is corrected here:

* the three Google page-count refusals measured on this arm are **not caused by the guard** — the
  guard is inert on those two documents and the arm's bytes for them are the all-hoist bytes;
* the refusals come from the arm's own bytes. The agent's independent rebuild of the same prose
  recipe produced a **different** 330 docxml (`f7ef3e44...` against this arm's `00179ac9...`), so
  the attempt-4/5/6 hoist arm is **not uniquely determined by the prose** in the attempt-5 and
  attempt-6 findings;
* the exact bytes this attempt measured are saved as
  `FINDINGS/26DEC-HOIST-ARM-ATTEMPT7-RECONSTRUCTED.patch` (394 lines, `git apply` at HEAD
  `86cd59adce42ed88`). The next run must start from that patch and not re-derive the arm from prose.

The refutation stands on the measured bytes (Google refusals 0 -> 3 on this arm), and the page-slack
lever is closed as inert: it cannot be the mechanism that clears Prakashan because it never fires
there.
