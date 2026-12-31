# SPACER-FOLD-BELOW-301 — is there a docx-visible predicate that admits the fold on the three losers?

**One-line answer:** No. The only docx-visible predicate that separates `29_dot_leaders_txtpos` from
`eq-fraction-03`, `form16-part-b` and `table-with-no-header-row` is the spacer's own gap (317 vs
301/168/247 twips) — the floor already landed at `SPACER_FOLD_MIN_TW = 301`. The negative-dy hint
is not a document or spacer property: it is a Google-render measurement of runs that are **inside**
tolerance at HEAD and therefore do not appear anywhere in the committed store.

---

## 0. Provenance

MEASURED — read from the repository at `kavopdf/app` HEAD (clone `/scratch/work/CS2`):

- `benchmarks/gverify/<name>.json` (the committed Google store): `failed[]`, `engine`, `docxml`,
  `displacement{n_out, med_dy, worst_dy, runs_matched, pages[], out_runs[]}`.
- `tools/engine-verify/--help/<name>.docx`: the built corpus .docx, read directly for every
  `w:spacing` spacer paragraph and every `wp:extent`.
- `tools/p2w-bench/verify_google.py:6588-6596`: `out_runs` is the **top 40 by |dy|** of the runs that
  are out of tolerance *in the state being measured* (`_tol = clamp(0.35*size, 1.5, 4.5)` pt).
- `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`: `spacerFoldOk` (l. 414),
  `SPACER_FOLD_MIN_TW = 301` (l. 416), document scope in `write()` (l. 2514-2519),
  `hasTextBoxShape()` (l. 6198), the fold itself (l. 10484-10495).

NOT AVAILABLE: `/scratch/work/p2w/out/` does not exist. Spacer counts and declarations below were
therefore read from the repo's built .docx, not from that directory. For `table-with-no-header-row`
the built .docx's `word/document.xml` sha256 equals the store's `docxml`; for the other three it
does not (the store record was stamped on an earlier engine), but their spacer declarations agree
to the twip with the HEAD values measured in
`FINDINGS/18_dFOLD-DOSE-01-SPACER-FOLD-DOSE-31DEC-agent.md` §0.1, which is the cross-check used.

DERIVED — the fold's byte effect and the "folded" declarations are arithmetic on the engine
(l. 10484-10490): `fold ? before = spacerTw - 1, line = 1`, HEAD `before = round(0.70*(spacerTw-1)),
line = spacerTw - before`. The Google shifts after folding are MEASURED in that finding's own
re-renders (§0.1), **not** in the committed store — the committed store holds no post-fold record
for the three losers.

---

## 1. The four documents, as the committed store and the built .docx hold them

| document | store engine | failed checks | n_out | med_dy | worst_dy | out_runs listed (neg / pos) | median dy of listed | spacers in built .docx (`w:before`/`w:line`, gap tw) |
|---|---|---|---:|---:|---:|---|---:|---|
| `29_dot_leaders_txtpos` | `9a9320bcf5d05b07` (folded) | none — 42/42 | 0 | −1.2 | 5.8 | 2 (0 / 2) | +5.78 | 1: **221 / 96**, 317 (HEAD build) — folded record is **316 / 1** |
| `eq-fraction-03` | `60fe837710dee002` | 17, **18**, 23, 36, 37, 43, 47, 60 | 74 | +6.8 | 260.8 | 40 of 74 (3 / 37) | +59.06 | 1: **210 / 91**, 301 |
| `form16-part-b` | `dc5072e4a11656a6` | **18**, 44, 59 | 98 | −6.8 | 144.5 | 40 of 98 (40 / 0) | −27.27 | 3: **116 / 50** (166), **0 / 1** (1), **117 / 51** (168) |
| `table-with-no-header-row` | `dc5072e4a11656a6` | **18** only (46/47) | 196 | +11.1 | 371.7 | 40 of 196 (2 / 38) | +30.26 | 1: **172 / 75**, 247 |

Reading the table:

- `29`'s committed record is the **post-fold** build (`9a9320bcf5d05b07`, 31 Dec, clean). Its
  pre-fold committed record is stale, in `FINDINGS/gverify-refused-04dec/29_dot_leaders_txtpos.json`
  (`070054f9fae91c57`, n_out 8, med_dy +0.7, 41/42, fails `18_displacement`).
- The three losers' records are pre-fold and are the ones attempt 91 raised n_out on.
- **The sign of dy does not separate them.** The losers' `out_runs` are positive-dominated on
  `eq-fraction-03` (37/40) and `table-with-no-header-row` (38/40) and negative-only on
  `form16-part-b` (40/40); `29`'s own two out runs are both positive (+5.78). `med_dy` is +6.8,
  −6.8, +11.1, −1.2 — every sign appears on both sides of the line.
- `out_runs` is the top 40 by |dy|, so it is a tail sample, not a distribution. The runs that
  actually cross when folded are by definition *not in it*.

## 2. What the fold would change on each

| document | spacer HEAD → folded (tw) | measured Google shift | effect on the check |
|---|---|---|---:|
| `29_dot_leaders_txtpos` | 221/96 → 316/1 | 3.49 pt (blocks below the spacer move up) | n_out 12 → 0 on failing pages; 42/42, **CLEAN** |
| `eq-fraction-03` | 210/91 → 300/1 | 3.17 pt | n_out 74 → 75; run `a` (10.9 pt, tol 3.81) dy −2.19 → −5.35 |
| `form16-part-b` | 116/50 → 165/1 **and** 117/51 → 167/1 | 0.53 pt (p1) / 0.59 pt (p2) | n_out 98 → 99 (p2 56 → 57) |
| `table-with-no-header-row` | 172/75 → 246/1 | 2.14 pt | n_out 196 → 200 (7 runs out, 3 back in) |

MEASURED (re-render, dose finding §0.1 and §1); the folded declarations are DERIVED from
l. 10484-10490. The crossing runs at HEAD were `a` −2.19, `0.00` (p2) −2.29, `Diesel`/`196`/`1,840`
−2.04 — all inside their tolerance before the fold, all negative.

## 3. Candidate predicates, and whether they separate 29 from the three

Every row is MEASURED off the built .docx or the store; "separates" = picks 29 and rejects all three.

| predicate (docx-visible unless noted) | 29 | eq-fraction-03 | form16-part-b | table-no-header | separates? |
|---|---|---|---|---|---|
| spacer gap > 301 tw | 317 | 301 | 166, 168 | 247 | **yes — the landed floor** |
| all `wp:extent` hairlines (≤2 pt) | yes | yes | yes | yes | no (already the doc scope) |
| `w:tbl` count | 1 | 1 | 2 | 1 | no |
| spacer count | 1 | 1 | 3 | 1 | no |
| spacer `before`/`line` ratio | 0.70/0.30 | 0.70/0.30 | 0.70/0.30 | 0.70/0.30 | no (same emitter) |
| max `wp:extent` long side | 483.3 | 73.9 | 510.2 | 510.2 | no |
| store: fails only `18_displacement` | yes (HEAD) | no | no | **yes** | no — the identical twin |
| store: `med_dy` sign | − | + | − | + | no |
| store: `out_runs` neg share | 0 % | 7.5 % | 100 % | 5 % | no |
| store: any negative out run | no | yes | yes | yes | picks 29 only by accident: the store's 29 record is *post-fold* |
| render: tightest in-tolerance run has dy < 0 | not in store | −2.19 | −2.29 | −2.04 | **not docx-visible and not in the store** |

## 4. Why no such predicate exists

1. **The fold is a fixed byte rewrite of one paragraph.** For any admitted document the emitter
   writes `before = gap − 1, line = 1` — the same construct, the same arithmetic, no per-document
   variation (DocxWriter l. 10484-10495). Two documents with identical spacers get identical
   folded bytes; there is nothing in the file for a predicate to read that says which one's
   Google render will tolerate the shift.
2. **The harm is decided by the render, not by the file.** Fidelity is lost exactly when a run
   that was *inside* tolerance at HEAD (|dy| ≤ clamp(0.35·size, 1.5, 4.5) pt) is pushed past it by
   the shift. Those runs are not in `out_runs` — `verify_google.py:6588` lists only runs already
   out — so the one quantity that decides the outcome is absent from the committed store for all
   four documents, and is not a property of the .docx at all.
3. **The proposed hint is refuted as a document signature.** "All three losers carry crossing runs
   with a negative dy at HEAD" is true (dose finding §1) but it is a statement about three
   *specific* runs that were not out at HEAD; it is not readable from the store (see 2) and the
   store-visible sign data does not even correlate (table §1: two losers are positive-dominated,
   `form16-part-b` is negative-only, `29` is positive).
4. **The floor is the only separator that is a mechanism, not a coincidence.** A gap is the one
   docx-visible number that correlates with the harm, because the fold's shift is proportional to
   it (3.49 / 3.17 / 2.14 / 0.53 pt for gaps 317 / 301 / 247 / 166). On four documents any other
   feature can be made to separate — e.g. "fewer than 10 000 characters after the spacer", true
   for 29 alone — but with n = 4 that is overfitting, not a predicate, and it would have no
   mechanism behind it.
5. **The gate is the correct discriminator and it already exists.** `regress.py` refused attempt
   91 precisely because the effect is only knowable after a Google render. A predicate that needs
   the render cannot live in `DocxWriter`; it can only live in the gate, which is where it is.

## 5. Engine change proposed

**None.** `SPACER_FOLD_MIN_TW = 301` stands. The evidence supports no narrower or wider predicate:
the hairline-only document scope (l. 2514) is already as far as docx-visible evidence reaches, and
the gap floor is the only further cut with a measured mechanism behind it.

If a future run wants to admit the sub-301 spacers, the only honest route is *not* an engine
predicate but a **measurement** one: fold, render in Google, and accept the document only when
`n_out` does not rise — i.e. the existing `regress.py` check, run per document. That costs a
Google render per candidate and cannot be expressed in the writer.

## 6. Caveats

- `out_runs` is truncated at 40 by `verify_google.py`; the neg/pos shares in §1 are shares of that
  tail sample, not of all `n_out` runs.
- `table-with-no-header-row`'s per-run attribution is unreliable (its HEAD render is displaced by
  up to 371.7 pt and duplicate labels re-pair); its aggregate 196 → 200 is solid, individual run
  attributions are not (dose finding §4.5).
- The three losers' folded Google renders are the dose finding's own re-measurements, not
  committed store records; no post-fold store entry exists for them.
- The built .docx for `29`, `eq-fraction-03` and `form16-part-b` do not hash-match the store's
  `docxml`; spacer declarations match the dose finding's measured HEAD values exactly.
