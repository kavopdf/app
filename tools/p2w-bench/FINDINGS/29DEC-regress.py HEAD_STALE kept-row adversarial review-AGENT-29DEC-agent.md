# Adversarial review — commit `d40c7eb62`, `tools/p2w-bench/regress.py`

Scope: the change to the `HEAD_STALE` loop in `docx_regressions()`, the helper
`_head_manifest_docxml()`, and the write-up
`tools/p2w-bench/FINDINGS/29DEC-REGRESS-STALE-ROW-WAS-TWO-ROWS-THE-LO-ALLOWANCE-COULD-NEVER-FIRE-29DEC-fixer.md`.

All line numbers are the committed file at `d40c7eb62` (HEAD of `kavopdf/app`).
Everything below was read from the tree; a python probe that imports `regress.py` and executes the
real loop (extracted verbatim from lines 1662–1696) is described in §6.

---

## 0. Verdict

* **(a) Does it loosen the gate?** **No** for the question that matters — no path is created on
  which a document that got *worse* in Google can be committed. There are **two** genuine
  widenings, both conditional on Google having *improved*: the intended OWNERSHIP 4t allowance
  (lines 1811–1826) and an **unannounced** one in `_net` (line 1855) that can revive the opt-in
  `P2W_ACCEPT_WORSE` exception (lines 1856–1858).
* **(b) Does it tighten in a way that could block legitimate work?** **Yes, in one undisclosed
  place and one latent place.**
  1. `displacement_worse()` (lines 1076–1120, called at 1932) now sees the moved rows, because
     `HEAD_DISP.pop(_d, None)` (line 1696) has silently become conditional on the NO BASELINE
     branch. The write-up states the opposite: *"`HEAD_DISP` is untouched (the 22 Dec displacement
     clause is unchanged)"*. It is not unchanged — its input set changes.
  2. `_head_manifest_docxml()` (lines 888–904) has **no freshness guard**, unlike the twin reader
     `gverify._manifest_docxml()` (gverify.py:367–386, `_trusted` at 383). A stale
     `benchmarks/DOCX-HASHES.json` — a *measured*, recurring event in this repo (see the note at
     regress.py:2546–2560) — makes the new test classify a "no before" row as a "before", which
     re-opens the exact 20 Dec defect the NO BASELINE rule exists to prevent, as a **false
     refusal**.

---

## 1. What the commit changes, exactly

| # | line(s) | change |
|---|---|---|
| 1 | 883–885 | new global `HEAD_STALE_DOCXML = {}` |
| 2 | 888–904 | new `_head_manifest_docxml()` — `git show HEAD:benchmarks/DOCX-HASHES.json`, returns `{doc: sha256}` or `{}` |
| 3 | 1044 | filled beside `HEAD_STALE` at 1041–1043: `HEAD_STALE_DOCXML[name] = d.get("docxml") or ""` |
| 4 | 1662–1670 | the loop now tests `_manifest.get(_d) == HEAD_STALE_DOCXML.get(_d)`; on a match it prints `docx: BASELINE ...` and `continue`s **before** the two pops at 1674 and 1696 |

Everything downstream is unmodified. The two pops are now reachable only for a non-matching row.
`HEAD_STALE` itself (line 1041–1043) is unchanged, and so is the exclusion at line 1477.

*Note on evidence:* the clone is `--depth 1` and `d40c7eb62` is the root commit, so
`git show d40c7eb62` shows the whole tree and **no pre-change diff is retrievable**. The pre-change
body of the loop is inferred from the write-up's own quotation of it (only
`for _d in sorted(HEAD_STALE): ... g_before.pop(_d, None)` at "regress.py:1613/1618") and from the
fact that the `HEAD_DISP.pop` at 1696 now sits after the new `continue` at 1670. That inference is
what §4.1 rests on; it is the only place in this review where I argue from the write-up rather than
from a diff.

---

## 2. Consumers of `g_before`, enumerated

`g_before` is read at exactly these places after the loop (verified by grep):

| clause | lines | test |
|---|---|---|
| LibreOffice allowance | 1811–1826 | `_d not in g_before` → keep (1814); `g_after[_d] < g_before[_d]` → ALLOWED (1816–1817) |
| Google check-count veto `_gbad_all` | 1850–1851 | `d in g_before and g_after[d] > g_before[d]` |
| `_net` | 1855 | `sum(max(0, g_before[d] - g_after[d]) for d in g_after if d in g_before)` |
| `displacement_worse()` | 1118–1120 (called 1932) | `_cf = g_before.get(_d)` — the "bought a check" exemption |

So keeping a row in `g_before` flips **all four** clauses from blind to sighted for that row. The
write-up names two of them (`_gbad_all`, `_net`); the allowance is the point of the fix; the fourth
(`displacement_worse`) is not mentioned and is the subject of §4.1.

`HEAD_DISP` is read only at 1113 and 1115, inside `displacement_worse()`.

---

## 3. (a) Is it a loosening?

### 3.1 No new route for a document that got worse in Google — proof by exhaustion

For a moved row `d` (a "1" row, kept in `g_before`) that got **worse** in Google
(`g_after[d] > g_before[d]`):

* the allowance at 1816 cannot fire — it requires `g_after[_d] < g_before[_d]`;
* `_gbad_all` at 1850 now contains `d` → refusal at 1863–1868, unless `d` is named in
  `P2W_ACCEPT_WORSE` (line 1849, opt-in, operator-written, and even then gated by `_net` at 1856);
* even if the count clause were somehow bypassed, the check-**name** clause at 1897–1911 reads
  `HEAD_FAILED_NAMES` (filled for *every* committed row at 1016, stale or not) and refuses a newly
  failing name.

**Before this commit**, such a row was popped from `g_before` and could not be seen by `_gbad_all`
or `_net` — but the name clause at 1897 still covered it (it is scoped to "every document present on
both sides", per the comment at 1893–1896). So the direction of the change is *toward* coverage, not
away from it.

Probe output (real loop, real `displacement_worse`, `g_before = {docA: 40}`):

```
g_after=41 : _gbad_all=[('docA', 40, 41)]  _net=0  allowance_fires=False  displacement_worse=[('docA', (0, 0.0), (1, 3.0))]
g_after=39 : _gbad_all=[]                  _net=1  allowance_fires=True   displacement_worse=[]
g_after=40 : _gbad_all=[]                  _net=0  allowance_fires=False  displacement_worse=[('docA', (0, 0.0), (1, 3.0))]
```

### 3.2 The one real widening that is *not* the point of the fix: `_net`

`_net` (1855) is the corpus net improvement that decides whether the opt-in exception survives:

```
1856    if _accepted and _net <= sum(b - a for _d, a, b in _accepted):
1857        _gbad = _gbad_all      # exception voided, everything refused
```

A moved row's Google gain contributed **0** to `_net` before this commit and contributes its full
`g_before - g_after` now. Concrete difference: `P2W_ACCEPT_WORSE=docX` with `docX` 42 → 43
(loss 1) and a moved document that gained 2 checks.

* before: `_net = 0`, `0 <= 1` → exception voided → `docX` refused;
* after: `_net = 2`, `2 <= 1` is false → `docx: ACCEPTED docX  Google 42 -> 43 failing, net corpus -2` → lands.

Is that wrong? Substantively no — the gain is real and Google really is better on net, which is
what `_net` is for. But it is a **behaviour change the write-up does not disclose**, and it is a
loosening of the *only* opt-in escape hatch in the file. If the exception is meant to be bounded by
the same measurement that justified the exception (the changed documents), that bound is now gone.

### 3.3 A hole this commit closes (credit where due)

Line 1475–1477 excludes every `HEAD_STALE` row from `_newly_refused`. So a document that this
change moved *and* that Google now refuses at 2 pages was, before this commit, excluded from the
refusal clause at 1475 **and** popped out of `g_before` → invisible to `_gbad_all` → the gate could
pass a commit that turned a rendering document into a Google refusal. With the row kept,
`g_after[d] = refused_fails()` (≈47, see `refused_fails()` at 836–878 and the assignment in
`google_failed_now()`) vs a small `g_before[d]` → `_gbad_all` refuses it. That is a genuine
tightening and it is not in the write-up either.

---

## 4. (b) Is it a tightening that could block legitimate work?

### 4.1 `displacement_worse()` — the undisclosed new refusal (lines 1076–1120, call at 1932)

Code path: `_head_manifest_docxml()` match → `continue` at 1670 → line 1696
`HEAD_DISP.pop(_d, None)` is **skipped** → `d` stays in `HEAD_DISP` → at 1112–1114 the candidate
loop `for _d in sorted(NOW_DISP)` no longer `continue`s on `_d not in HEAD_DISP` → the row is
compared.

Two consequences, both new for a "1" row:

* the **refusal** now fires: `_a[0] > _b[0]` (runs-out rose) and the count did not fall → appended
  to `bad` at 1121;
* the **exemption** at 1118–1120 also becomes reachable (`_cf = g_before.get(_d)` is now a number
  rather than `None`), so a row whose failing count fell is excused.

What the gate prints in the concrete case (a moved document, Google failing count flat at 40, runs
out 3 → 4, worst 2.10 → 5.30 pt):

```
  docx: BASELINE    413_tagged_pdf_actualtext          HEAD verdict is on document.xml 2dc4916a, the bytes HEAD's own
        build emitted - this change moved them, so HEAD is the before, and the LibreOffice allowance below can be evaluated for it
...
1 document(s) lose Google fidelity without gaining a check: more runs outside the 4-run displacement budget than the committed results had
  413_tagged_pdf_actualtext  runs out 3 -> 4, worst 2.10 -> 5.30 pt
18_displacement passes only when EVERY run is inside the budget, so a document already failing it can lose a great deal and keep its count.
A fidelity cost that buys a check is allowed; one that buys nothing is not.
```

Before this commit that same commit **passed** (the row was in neither `g_before` nor `HEAD_DISP`).

Is it a *false* refusal? Mostly not — the rule is exactly the rule `displacement_worse()`'s own
docstring states (1096–1101: "Displacement can only move when the bytes move, so a document whose
bytes this change altered is the one case a before/after comparison is FOR"), and the 22 Dec
precedent for the exemption (1118) is preserved. **But** it is a real new block on future work, and
the write-up says the clause is unchanged. Two things a reviewer should demand:

* the write-up must say so, because a fixer reading it will believe `displacement_worse` is out of
  scope when it now vetoes exactly the documents the fix was written to let through;
* the escape is `P2W_ACCEPT_WORSE=<doc>` (line 1113) which bypasses the comparison entirely with no
  `_net` check, unlike `_gbad` — so the two escape hatches are not equally bounded.

Also worth noting: `HEAD_DISP` is only filled for rows whose `checks_stamp` equals the tree's
(1027–1034, `CROSS_STAMP_DISP`), so the new sight does not produce a cross-instrument false
refusal. That guard is doing real work here and is not accidental.

### 4.2 `_gbad_all` now sees moved rows (1850–1868)

Legitimate by OWNERSHIP 4t ("Google must not get worse"). Two wrinkles:

* **no `checks_stamp` guard on the count.** The name clause at 1903 explicitly skips a pair whose
  stamps differ ("two check codes do not name the same check"); the count clause at 1850–1851 has
  no such guard. A document whose bytes moved *and* which is re-scored under a new check code — the
  case the 23 Dec comment at 1027–1037 documents for displacement — now has its count compared
  across instruments with nothing to stop it. Before the commit such a row was excluded from
  `_gbad_all` outright. This is the cheapest false refusal in the change.
* **the only escape is naming the document.** `P2W_ACCEPT_WORSE=doc` and `_net` must exceed the
  loss (1856). A coupled fix that costs one check on a moved document and gains three elsewhere
  lands; one that costs a check and gains nothing is refused, which is the intended rule.

### 4.3 Stale manifest → a "no before" row read as a "before" (lines 888–904 vs gverify.py:367–386)

This is the most serious latent problem, and it is a **false refusal** path.

`gverify._manifest_docxml()` trusts `DOCX-HASHES.json` only when
`at >= $(git log -1 --format=%ct -- app/src)` (gverify.py:383), with a second chance via
`_engine_commit_recorded_manifest()` (385). `regress._head_manifest_docxml()` (888–904) does
**neither** — it takes the `docx` map on any successful `git show`.

And a stale manifest is not hypothetical: regress.py:2546–2560 records it as *measured* on 29 Dec —
"the 02:00 run landed attempt 55 (engine 315bbe2480f682a8) and did not re-record
`benchmarks/DOCX-HASHES.json` (still 2026-12-28T23:11:02)" — and the file only *warns* about it.

Concrete failure: manifest written at build N-1, HEAD's engine is build N, and a committed
`benchmarks/gverify/<doc>.json` still carries build N-1's `docxml` (the run re-measured only some
rows). Then:

1. `_verdict_on_this_build` (1152–1176) is false for that row → it is in `HEAD_STALE` (1041);
2. `_manifest[doc] == HEAD_STALE_DOCXML[doc]` is **true**, because the manifest is the *old* build's
   map and the row is the *old* build's record — they agree with each other and neither describes
   HEAD's engine;
3. the row is kept in `g_before` as a "before" (1665–1670) — although HEAD's engine never emitted
   those bytes, which is the (2) case the rule says must be popped;
4. an honest re-measure that reads one check *better* than that stale number is then refused:
   `1 document(s) fail MORE of Google's 42 checks than the committed results: <doc> 40 -> 41
   failing / Google is the renderer the user opens. LibreOffice agreeing is not a defence.`

That is verbatim the 20 Dec defect (`table-across-page-break-repeated-header`, docxml 20c50434,
"refused the store that had just become true", 1626–1632) re-entering through a stale manifest.
The fix: call `gverify._manifest_docxml` per document (it returns `None` when untrusted) or
replicate the `_trusted` test at 383–385, and treat "manifest untrusted" as "pop everything, exactly
as before".

### 4.4 Smaller notes

* `_head_manifest_docxml()` is called unconditionally at 1662, before the loop, so every gate run
  pays one `git show HEAD:<path>` (~0.8–2.7 s on this pod per the comment at 990–993) even when
  `HEAD_STALE` is empty — which is the normal case.
* The `docx: ALLOWED` line (1820–1826) is printed *before* the refusal clauses at 1863/1911/1933.
  A commit can therefore print `docx: ALLOWED <doc> ... Google improved` and then be refused for a
  *different* document. Pre-existing, but now more likely to be seen, because the allowance is live
  for moved rows for the first time.
* The allowance is only *one* of the two refusals such a commit faces. `debt_ratchet()`
  (778–822) still demands `DEBT-JUSTIFIED.json` for a document whose share@5 rises above the frozen
  level. The 29 Dec attempt-60 case shows this: `DEBT-JUSTIFIED.json` already carries 413 and 414
  with the full reason. So the fix makes the gate *print* `ALLOWED`; it does not by itself let such
  a commit land. Worth saying plainly, because the write-up's "the gate could not read the Google
  gain it had itself measured" implies the allowance was the only blocker.
* Nothing programmatically parses `docx: BASELINE` / `docx: NO BASELINE` (grep over `*.py`, `*.sh`:
  only `regress.py` and FINDINGS files mention them), so the new line format breaks no consumer.

---

## 5. The concrete case in the write-up, run through the code

Attempt 60 (`18_displacement`, engine `3fd8de454c1d069e`), as recorded in
`tools/p2w-bench/DEBT-JUSTIFIED.json` for `413_tagged_pdf_actualtext` and
`414_transparency_softmask`: Google **41/42 → 42/42**, "0 checks lost"; LibreOffice share@5
0.38 → 0.78 and 0.00 → 0.06; "blast radius 3 of 244 word/document.xml: 410, 413, 414".

With the commit, for 413 (stored `docxml` == HEAD's manifest entry):

```
  docx: BASELINE    413_tagged_pdf_actualtext          HEAD verdict is on document.xml <sha8>, the bytes HEAD's own
        build emitted - this change moved them, so HEAD is the before, and the LibreOffice allowance below can be evaluated for it
  docx: ALLOWED  413_tagged_pdf_actualtext              0.38 -> 0.78 in LibreOffice, Google 1 -> 0 failing
  docx: 1 LibreOffice regression(s) allowed - Google improved on the same
        document, and Google is the renderer the user opens.
```

Before the commit the same row printed only
`docx: NO BASELINE 413_tagged_pdf_actualtext ... which this build does not emit`, was popped at
1674, and was kept by the `_d not in g_before` branch at 1814 — i.e. the gate refused a
LibreOffice rise on a document that had just become 42/42 in Google, which is precisely what
OWNERSHIP 4t (OWNERSHIP.md:689–722) forbids. That part of the change is right, and it is right for
the right reason.

---

## 6. The probe

`/scratch/work/probe/probe.py` (not committed; the repo was not modified) does:

1. `sys.path.insert(0, "…/tools/p2w-bench"); import regress as R` — import is side-effect free
   (`main()` is guarded at the bottom);
2. extracts lines 1662–1696 of `regress.py` verbatim, dedents by 4, and `exec`s them against the
   module's real `HEAD_STALE` / `HEAD_STALE_DOCXML` / `HEAD_DISP` dicts, a stubbed
   `_head_manifest_docxml`, and a `g_before`;
3. prints `docA in g_before`, `docA in HEAD_DISP`, then evaluates the real
   `R.displacement_worse(gb, g_after)` and re-derives `_gbad_all`, `_net` and the allowance
   predicate exactly as written at 1850–1856 and 1814–1816.

It does **not** run `docx_regressions()` or the corpus. Results are in §3.1 and §0; the "2" row
behaves exactly as before (`docA in g_before=False`, `docA in HEAD_DISP=False`, `g_before == {}`).

---

## 7. Recommendations (in order of value)

1. Guard the manifest: make `_head_manifest_docxml()` return `{}` when the manifest's `at` predates
   the newest `app/src` commit — i.e. reuse `gverify._manifest_docxml()` rather than re-implementing
   it (§4.3). This is the only finding that can cause a *wrong* refusal.
2. Add a `checks_stamp` guard to the `_gbad_all` comparison at 1850–1851 for rows whose bytes moved,
   mirroring the guard the name clause already has at 1903 (§4.2).
3. Correct the write-up: `HEAD_DISP.pop` at 1696 is now inside the NO BASELINE branch, so
   `displacement_worse()` gains the moved rows. Either state it as a deliberate consequence or move
   the pop back above the new `continue` (§4.1).
4. Note the `_net` widening (§3.2) in the write-up, and decide whether the accept exception should
   be bounded by the changed documents only.
5. Call `_head_manifest_docxml()` only when `HEAD_STALE` is non-empty (§4.4).

---

## Open questions

* The pre-change body of the `HEAD_STALE` loop is **not retrievable** from this clone (single root
  commit `d40c7eb62`, no parent). §4.1 assumes the `HEAD_DISP.pop` at 1696 was reached for every
  stale row before the change — inferred from the write-up's quotation of the old loop and from the
  new `continue` at 1670, not from a diff. If a fuller history exists elsewhere, `git show` on the
  parent would settle it.
* Whether `benchmarks/DOCX-HASHES.json` is in fact refreshed on every engine commit in practice is
  not stated anywhere I read; the tree only records that it once was not (regress.py:2546–2550).
  The severity of §4.3 depends on how often that happens.
* I did not run `docx_regressions()` against the corpus (deliberately, per the brief), so the claim
  "`regress.py --check` PASS on the clean tree" from the write-up is taken on trust, not re-measured.
