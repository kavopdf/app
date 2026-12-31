# REGRESS GATE AUDIT — `tools/p2w-bench/regress.py` "no document gets worse" refusal test

**Date:** 1 Jan 2027 · **Auditor:** explore agent · **Repo:** `kavopdf/app`, clone at commit `31a606c`
("claim: fixer takes the slot"), depth 1 (no history available in the clone — see *Limits*).

**Question put:** what does the "N documents lose Google fidelity without gaining a check" refusal
test compare, against which baseline, is it symmetric, is its threshold justified, and can it
produce a false refusal?

**Short answer:** the message is one clause, `displacement_worse()`. It compares one reported integer
per document — `displacement.n_out` — between HEAD's committed gverify record and the working-tree
record, and refuses any rise of 1 or more unless the same document's *count of failing Google checks*
strictly fell. The baseline is HEAD (the last committed state), not the 15 Nov baseline. It is
asymmetric: a gain anywhere else never offsets a loss. It is justified by one measured finding
(21 Dec, five documents, +1 run each). It can produce a false refusal, by at least three named
mechanisms.

---

## (a) What the test compares, and against what baseline

The refusal string is produced in one place only, at the end of `docx_regressions()`:

    regress.py:1963   _dbad = displacement_worse(g_before, g_after, accept=_accept)
    regress.py:1965   _lines = ['%d document(s) lose Google fidelity without gaining a check: more runs outside'
    regress.py:1966             ' the 4-run displacement budget than the committed results had' % len(_dbad)]

The comparison itself, in full:

    regress.py:1143   for _d in sorted(NOW_DISP):
    regress.py:1144       if _d not in HEAD_DISP or _d in accept:
    regress.py:1145           continue
    regress.py:1146       _b, _a = HEAD_DISP[_d], NOW_DISP[_d]
    regress.py:1147       if _a[0] <= _b[0]:
    regress.py:1148           continue
    regress.py:1149       _cf, _ca = g_before.get(_d), g_after.get(_d)
    regress.py:1150       if _cf is not None and _ca is not None and _ca < _cf:
    regress.py:1151           continue   # bought a check: the trade every coupled fix makes
    regress.py:1152       bad.append((_d, _b, _a))

So the compared quantity is the **first element of the tuple**, `_a[0]` vs `_b[0]` — i.e. `n_out`
only. `worst_dy` (`_a[1]`, `_b[1]`) is **printed, never compared** (`regress.py:1968-1969` prints
"worst %.2f -> %.2f pt"; nothing reads index 1 as a condition). A document whose worst displacement
doubles but whose `n_out` does not rise is not refused by this clause.

**What `n_out` is.** It is a *report* field of check `18_displacement` in `verify_google.py`:

    verify_google.py:6592   checks["18_displacement"] = (0, len(bad_pages), not bad_pages, {
    verify_google.py:6595       "pages": page_report, "n_out": sum(p["n_out"] for p in page_report),

and `page_report` is appended **only for a page that fails**:

    verify_google.py:6547        _budget = max(2, -(-len(ds) * 5 // 100))
    verify_google.py:6549        if _fails:
    verify_google.py:6550            bad_pages.append(pg)
    verify_google.py:6551            page_report.append({

I verified this against the committed store: in all 244 records `displacement.n_out` equals the sum
of `pages[].n_out`, and **no document that passes `18_displacement` has a non-zero `n_out`** (0 of
244). Consequences: (1) `n_out` is 0 for a passing document, so this clause can only ever fire on a
document that is *already failing* `18_displacement` — **189 of the 244 committed documents** today;
(2) `n_out` is a sum over *failing pages only*, not a document-wide count; (3) the fourth element of
the check tuple is explicitly a report, not a verdict:

    verify_google.py:6522    # It is a report and never a verdict: nothing below reads it, and `bad_pages` - the tuple's
    verify_google.py:6557    # WHAT THE COUNT IS MADE OF, reported and never scored (the fourth element, see the note in

The gate therefore makes a **reported-not-scored** field decisive.

**The baseline.** HEAD — the last committed state. `HEAD_DISP` is read from the committed blobs, not
from the working tree:

    regress.py:1016    r = sh("git ls-tree -r --name-only HEAD benchmarks/gverify 2>/dev/null", timeout=60)
    regress.py:1030        txt = blobs.get("HEAD:%s" % rel)          # one git cat-file --batch of HEAD's blobs
    regress.py:1069        elif isinstance(_dp, dict) and _dp.get("n_out") is not None:
    regress.py:1070            HEAD_DISP[os.path.basename(rel)[:-5]] = (int(_dp.get("n_out") or 0),
    regress.py:1071                                                     float(_dp.get("worst_dy") or 0.0))

`NOW_DISP` is read from the working tree files `benchmarks/gverify/*.json`
(`regress.py:1086-1102`). **It is not the frozen 15 Nov baseline.** That baseline
(`RANK_BASE = benchmarks/RANKING-BASELINE.csv`, `regress.py:57`) governs only the LibreOffice
share@5 leg (`regress.py:1643`, "vs the 15 Nov baseline"), and `previous_table()` explains why the
15 Nov file is not enough for the ratchet:

    regress.py:272    A BASELINE IS NOT ENOUGH ON ITS OWN. RANKING-BASELINE.csv is the 15 Nov starting point, so a

**No tolerance.** `regress.py:1147` is `<=`, so a rise of exactly **one** out-run is a refusal. There
is no noise floor, no percentage, and no minimum document size.

The message's "the 4-run displacement budget" is a shorthand: the budget is per page and
data-dependent (`verify_google.py:6547`: `max(2, ceil(0.05 * n))`), not a fixed 4.

---

## (b) Does the gate distinguish the three cases? Yes, in three separate clauses

**(i) A document that LOST a check it had.** Two clauses catch it.

Count clause (`regress.py:1881-1882`):

    regress.py:1881    _gbad_all = [(d, g_before[d], g_after[d]) for d in sorted(g_after)
    regress.py:1882                  if d in g_before and g_after[d] > g_before[d]]

Name clause (`regress.py:1929-1941`), which compares the *set* of failing check names, not the count:

    regress.py:1929    for _d in sorted(set(HEAD_FAILED_NAMES) & set(NOW_FAILED_NAMES)):
    regress.py:1939        _added = sorted(_new[0] - _old[0])
    regress.py:1940        if _added:
    regress.py:1941            _stale_names.append((_d, _added))

with its own instrument guard:

    regress.py:1934        if _old[1] and _new[1] and _old[1] != _new[1]:
    regress.py:1938            continue

**Case (i) is covered twice**: once by the count, once by the name set.

**(ii) A document whose out-run COUNT got worse without losing a pass/fail check.** This is exactly
`displacement_worse()` (`regress.py:1108-1152`, quoted in (a)). The docstring states the gap it
exists to close:

    regress.py:1110    WHY A CHECK COUNT IS NOT ENOUGH TO JUDGE AN ARM. `18_displacement` is ONE check that passes
    regress.py:1111    only when EVERY matched run is within the 4-run budget, so a document already failing it can
    regress.py:1112    lose a great deal of fidelity and its check count does not move.

**Case (ii) is covered by the `n_out` clause only**, and the refusal at 1965 is the message quoted
in the brief.

**(iii) A document that was already failing and whose failing check CHANGED.** The count clause is
blind to it; the name clause catches it. The code says so twice:

    regress.py:1904    # went 29 -> 28, because it gained another check in the same arm. The row is in HEAD_STALE, so
    regress.py:1906    # looks at it. A count is not a check name: a swap of one check for another is invisible to it.

and the 27 Dec case at `regress.py:1916-1924` (`75_merged_header_cell_three_columns`, failed set swaps
64,65 -> 64,66 at the same 43/47). Mechanically: `_added = _new[0] - _old[0]` is non-empty for
{X} -> {Y}, so a swapped failing check IS a refusal — but only when both records carry the same
`checks_stamp` (`regress.py:1934`). If a document fails the *same* checks and only the magnitudes
move, nothing fires; that is case (ii)'s job and only `n_out` speaks to it.

Note that the two 1 Jan attempts in the brief are **not** this clause: attempt 105
(`balance-sheet-and-profit-loss` 46/47 -> 45/47, `44_header_footer`) and attempt 106 (`eway-bill`
-`25_invisible_text`, `purchase-order` -`59_shape_anchor`) are check **losses** caught by the count
and name clauses; the recorded reasons in `tools/p2w-bench/ATTEMPTS.json` ("2 documents LOST a check",
"2 checks gained ... and 2 LOST") confirm it. The fidelity clause fired on attempts **91** (3 docs:
`eq-fraction-03` 74->75, `form16-part-b` 98->99, `table-with-no-header-row` 196->200) and **103**
(2 docs: `55_sidebar_box_beside_body` 36->37, `table-of-contents-dot-leaders` 17->61) — verbatim
output quoted in `FINDINGS/31DEC-...-ATT103-...-fixer.md:57-62`.

---

## (c) Is the gate symmetric? No — any single loss is fatal

* `displacement_worse()` returns `bad` and `regress.py:1973` **returns** the refusal; there is no
  aggregate, no netting, and no count of gains. A document's own escape is narrow and self-only:
  `_ca < _cf` (`regress.py:1150`) — *that document's* failing-check count must have strictly fallen.
  A gain on a different document is invisible to the clause.
* `_gbad_all` (`regress.py:1881-1882`) is a per-document veto, and the refusal at `regress.py:1894`
  fires if the list is non-empty.
* `_net` **exists but is not a general offset** — it is consulted only for documents explicitly named
  in `P2W_ACCEPT_WORSE`:

      regress.py:1880    _accept = {s.strip() for s in (os.environ.get('P2W_ACCEPT_WORSE') or '').split(',') if s.strip()}
      regress.py:1886    _net = sum(max(0, g_before[d] - g_after[d]) for d in g_after if d in g_before)
      regress.py:1887    if _accepted and _net <= sum(b - a for _d, a, b in _accepted):

  Everything not named is vetoed per document (`regress.py:1879`: "Everything not named is still
  vetoed per document").

**Measured demonstration of asymmetry:** attempt 91 gained **3 checks** and lost **0**, and was still
refused by `displacement_worse` for three `n_out` rises of +1, +1, +4 (ATTEMPTS.json, 18_displacement
history, "3 checks gained ... 0 checks lost ... regress.py --check REFUSED: 3 documents lose Google
fidelity"). The gains did not offset.

---

## (d) Is the threshold justified in-repo by measurement? Yes, by one finding — with a caveat

The rule was introduced by:

    FINDINGS/21DEC-THE-CELL-GROWTH-ARM-IS-70PT-BETTER-ON-ONE-AND-WORSE-ON-FIVE-21DEC-relay.md

(note: repo-root `FINDINGS/`, not `tools/p2w-bench/FINDINGS/`). The measured numbers it rests on,
lines 25-32:

    | document | Google | runs out of tolerance | worst pt |
    | `351_omr_answer_sheet` | 40/42 → 40/42 | 65 → 65 | **85.4 → 15.1** |
    | `314_tender_rfp_boq` | 44/47 → 44/47 | **69 → 70** | 44.6 → 44.6 |
    | `325_demat_holdings_statement` | 46/47 → 46/47 | **80 → 81** | 56.7 → 56.7 |
    | `326_itr_computation` | 44/47 → 44/47 | **72 → 73** | 78.9 → 78.9 |
    | `333_datasheet_spec_tables` | 45/47 → 45/47 | **112 → 113** | 56.8 → 56.8 |
    | `381_incident_report_timeline` | 45/47 → 45/47 | **63 → 64** | 96.6 → 96.6 |

and the rule stated at lines 65-75:

    `18_displacement` is **one** check that passes only when **every** matched run is inside the 4-run
    budget. A document already failing it keeps its count however much fidelity it loses ...
    `regress.py` now reads the two numbers the records already carry. New clause `displacement_worse()`:
    a document whose Google `n_out` **rose** is refused, unless its failing-check count **fell** in the
    same change ...
    * on the arm: **REFUSED**, naming all five with `runs out 69 -> 70, worst 44.60 -> 44.60 pt`;
    * at HEAD: **PASS**, no false refusal.

Supporting mechanism measurement, lines 37-39 and 43-55: on `326_itr_computation` the movement is not
one run — `ANANYA RAO` and `Place: Bengaluru Date: 18-03-2024` move **25.62 → 38.07 pt** and
`e-Filed under the Digital Signature of t` joins the out-of-tolerance set at 39.87 pt; each of the
five restores one real `w:before` gap (5922 / 8691 / 5969 / 5711 / 7301 twips) that "Google lays ...
about 12 pt away from where the page drew it" (line 55). The same numbers are restated in the code
comment (`regress.py:1112-1120`).

**Caveat on the threshold itself.** No document in the repo sets out why *one* extra out-run is a
refusal rather than noise, and for four of the five measured documents the worst displacement is
**unchanged** (44.6→44.6, 56.7→56.7, 56.8→56.8, 96.6→96.6) — the evidence for those four is the
single marginal run crossing its tolerance, nothing more. The repo also records that the matcher's
own out-run list contains pairing artefacts (`tools/p2w-bench/FINDINGS/21DEC-WHERE-THE-RESIDUAL-
DISPLACEMENT-SITS-ON-THREE-DOCS-AND-WHICH-WORST-RUNS-ARE-PAIRING-ARTIFACTS-21DEC-agent.md:24-25`,
"Several of the named 'worst runs' are pairing artifacts"). So "one run = one refusal" rests on one
6-document measurement in which the worst-run number did not move for 4 of them. **Not found:** any
in-repo measurement of a *false positive rate* for a +1 `n_out` rise.

---

## (e) Can the gate produce a FALSE refusal? Yes — three mechanisms

**M1 — the count clause has no instrument guard (cheapest, live today).** The displacement clause and
the name clause both refuse to compare across two different check codes:

    regress.py:1067        if _stamp and _stamp != _checks_now():
    regress.py:1068            CROSS_STAMP_DISP.append((os.path.basename(rel)[:-5], _stamp))
    ...
    regress.py:1934        if _old[1] and _new[1] and _old[1] != _new[1]:   # name clause: skip, do not compare

The **count** clause (`regress.py:1881-1882`) has no such guard. The measured precedent is recorded in
the file itself at `regress.py:1050-1057`: re-scoring the corpus on a new check code with every
`word/document.xml` identical made six documents "lose fidelity" — `375_attendance_register` 322 -> 360
runs out of the same 459 matched, `80_gstin_pan_cin_ifsc_table` 57 -> 58 of the same 60 — and
"Refusing that would have blocked a measurement correction in which no document got worse". The same
class of event read through the *count* clause is a false refusal with no guard at all. The 29 Dec
adversarial review names this exactly:

    tools/p2w-bench/FINDINGS/29DEC-regress.py HEAD_STALE kept-row adversarial review-AGENT-29DEC-agent.md:186
      * **no `checks_stamp` guard on the count.** The name clause at 1903 explicitly skips a pair whose
      ... :191   `_gbad_all` outright. This is the cheapest false refusal in the change.

*Documents exposed:* every document whose bytes moved in the same change as a check-code change —
up to all 244; the measured precedent is 6.

**M2 — `n_out` is compared without its denominator, so "the matcher found more runs" reads as a
fidelity loss.** The code's own comment distinguishes the two readings and then leaves the gate unable
to tell them apart:

    regress.py:1054    # changed - and six documents "lost fidelity": 375_attendance_register 322 -> 360 runs out
    regress.py:1055    # of the SAME 459 matched, 80_gstin_pan_cin_ifsc_table 57 -> 58 of the same 60. The
    regress.py:1056    # denominator did not move, so this is not the matcher finding more runs; the new code

i.e. a rise accompanied by a rising denominator is *not* a fidelity loss — but `NOW_DISP`/`HEAD_DISP`
store only `(n_out, worst_dy)` (`regress.py:1070-1071`, `1101-1102`) and the record's own
`runs_matched` (`verify_google.py:6594`) is never read by `regress.py`. A document that pairs more
runs (a `17_matched_runs` gain) and therefore counts one more out-run is refused as a fidelity loss
while it in fact matched more of the source. *Exposed:* the 189 documents that fail `18_displacement`.

**M3 — the "bought a check" escape needs `g_before`, and a stale row has none.** `regress.py:1149-1150`
excuses a rise only if `_cf` is a number; a row popped out of `g_before` as `NO BASELINE` has
`_cf is None` and cannot be excused. The gate records this happening, with numbers:

    regress.py:1716    # committed verdict is 3 failing checks, the tree emits a document.xml that verdict was not
    regress.py:1717    # taken on, and re-measuring honestly moved it to 2 failing - a GAIN. Because `g_before`
    regress.py:1718    # no longer held it, `displacement_worse()` found `_cf is None`, could not see the gain, and
    regress.py:1719    # refused the commit on `runs out 451 -> 465`. The measured document gained a check and the
    regress.py:1720    # gate called it a fidelity loss.

That specific hole was closed on 22 Dec by `HEAD_DISP.pop(_d, None)` (`regress.py:1727`), which removes
the stale row from the displacement baseline as well. It is closed **only for rows in `HEAD_STALE`**,
and only when `_head_manifest_docxml()` returns a trusted manifest (`regress.py:921`, `933`).

**A fourth path that existed and is now closed (recorded so it is not re-opened).** The 29 Dec review
§4.3 (`...29DEC-agent.md:196-224`) proved that a stale `benchmarks/DOCX-HASHES.json` made the manifest
agree with a stale row, so a row HEAD's engine never emitted was kept as a "before" and an honest
re-measure reading one check worse was refused — "That is verbatim the 20 Dec defect ... re-entering
through a stale manifest" (line 223). The current tree **does** carry the trust test the review said
was missing (`regress.py:921`: `_trusted = _t is not None and _eng is not None and _t >= _eng`;
`regress.py:933`: `return v if _trusted else {}`). Reading the code, that path is closed.

**Not a false refusal, and worth stating:** `worst_dy` is printed and never compared, so a document
whose worst run goes from 20 pt to 170 pt while `n_out` stays flat passes this clause. That is the
opposite error (a false pass), and it is the price of comparing `n_out` alone.

---

## Verdict

**The gate is measuring what its own rule says — one reported integer (`n_out`) per document against
HEAD's committed record, refused on a rise of one unless that same document's failing-check count
strictly fell — but the rule it implements is narrower than the words "no document gets worse": it is
one-sided (no gain anywhere offsets a loss), it makes a report-only field decisive, and three
named mechanisms (unguarded count clause across check codes, `n_out` without its `runs_matched`
denominator, and the stale-row escape that was closed only for `HEAD_STALE`) can refuse a document
that did not in fact get worse.**

---

## Limits of this audit

* The clone is `--depth 1` (single commit `31a606c`), so I could not read the diff that introduced
  `displacement_worse()`. Its introduction is dated and described in the repo's own record
  (`FINDINGS/21DEC-THE-CELL-GROWTH-ARM-IS-70PT-BETTER-ON-ONE-AND-WORSE-ON-FIVE-21DEC-relay.md:69`,
  and `ATTEMPTS.json`: "regress.py now carries that movement (displacement_worse())"); **not found:**
  the commit hash of that change.
* I did not run `regress.py --check` (it needs a built engine, a 244-document corpus and Google
  renders). All findings are from reading the code and the committed store (`benchmarks/gverify`,
  244 records, all carrying the tree's current `checks_stamp` `sha1:7f52ee3e28ef4e46`, so **M1 is
  latent, 0 documents exposed today**, not active).
* Nothing in the repo states a false-positive rate for a +1 `n_out` rise.
