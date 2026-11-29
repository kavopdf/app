# 47_margins on 380 - NOT a duplicate-key mispair, and the mispair hypothesis is now closed

**29 Nov 2026 · fixer slot 12:17 · agent B, code + store + committed findings; no fresh Google render**

The 28 Nov run left one question open on `380_runbook_terminal_output`: the document's 20 lines are
0.25 pt from the source, yet `47_margins` fails with 3 unregistered runs against a budget of 2. If those
three were really two runs counted twice, the fix is in `verify_google.py` and the document is fine. That
question is answered: **the pairing cannot count a run twice, and the failure is Google's face
substitution.**

## The pairing is injective by construction

The registration key is `(page, norm_word(text))` into a **list**, not a scalar:

    verify_google.py:5790   by_page[c["page"]][norm_word(c["text"])].append(j)

so a repeated token shares a bucket and nothing is overwritten. Claiming is one-to-one on both sides:

    verify_google.py:5835   for d, i, j in cand:
    verify_google.py:5836       if i in taken or j in used: continue
    verify_google.py:5837       taken[i] = j; used.add(j)

`taken` is keyed by source index and `used` stops one render run answering for two. The pair list walks
source indices once (`:5984-5992`), so the count is one per source run. The only many-to-one path is
`_inside` (`:5962-5970`), where several source runs deliberately share one render run - character-range
disambiguated by `claimed[j]`, and still one pair per source run.

The one dict in this path that can silently overwrite is `:4942`
`g_chars[(i, round(sp["bbox"][0], 2), round(sp["bbox"][1], 2))]`, which supplies the x of a piece inside a
merged run. It cannot change the pair count. `380` pairs 20 source runs to 20 render runs.

## What the count and the budget actually are

- count: `:4504` `out = [v for v in dd if abs(v) > DX_MED_TOL]` - one entry per pair.
- budget: `:4505` `budget = max(DX_TAIL_MIN, int(round(DX_TAIL_SHARE * len(dd))))`; with
  `DX_TAIL_MIN = 2` (`:4371`) and `DX_TAIL_SHARE = 0.05` (`:4370`) and 20 pairs, `max(2, 1) = 2`.
- "unregistered" = a pair whose render ink starts more than `DX_MED_TOL = 2.0` pt (`:4369`) from the
  source ink (`:4499-4500`).

Three pairs over 2.0 pt, against a budget of 2, is three real runs.

## The mechanism, and what already refuted the rest

The source draws `DejaVuSansMono`; Google substitutes a proportional face. Two committed measurements
agree: the same source under LibreOffice - same pairing key - counts 0
(`benchmarks/gverify-lo/380_runbook_terminal_output.json`: `17_matched_runs 20/20`, `worst_unregistered`
0, median 0.1), so the matcher does not manufacture the three; and today's 05:45 finding maps
`DejaVuSansMono -> Courier New` and gets **41/42 -> 42/42** in Google. That later 07:15 finding shows the
same change trades `47` for `53_embedded_faces` - the failure moves, the count does not.

`GOOGLE-IGNORES-CHARACTER-WIDTH-2424.md` closes the remaining lever: Google honours no `w:w` and no
`w:spacing`, so a face it lacks cannot be widened to fit.

## What this means for the next run

`47_margins` on `380` is not an instrument defect and needs no change to `verify_google.py`. It is the
same face-substitution defect as `60_text_column_right_edge`, charged by a different check: the document
is right, the face Google picks is wrong, and the two ways to fix a face - rename (breaks `53`) or embed
(measured a no-op this slot) - are both closed on today's evidence.

The instrument to print, if anyone wants the three pairs named: at `:4496-4504`, for each of the 3 `out`
pairs, source text and `xink`, render `xink`, and `g_runs[j]["font"]`. Expected: three mono runs short by
3-4 pt under the substituted face.
