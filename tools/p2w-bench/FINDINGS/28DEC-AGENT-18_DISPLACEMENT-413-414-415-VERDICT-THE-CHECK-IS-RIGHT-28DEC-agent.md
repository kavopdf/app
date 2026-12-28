# 18_displacement on 413 / 414 / 415 — VERDICT: REAL DISPLACEMENT

Read-only analysis of `kavopdf/app` (shallow clone, HEAD `43a98a0`, 28 Dec 2026).
Nothing in the repository was modified, committed or pushed.

## Verdict

**REAL DISPLACEMENT.** The `n_out == len(ds)` ("every run on the page is out") clause is
not a false positive on these three documents. `ds` is not a thin, unrepresentative
subset: on each of the three source pages there are **exactly two** text runs in total
(measured from the source PDFs), and `ds` holds **both** of them. Both are out
(9.82 pt and 21.82 pt against a tolerance of 3.85 pt). The page's entire text really
is displaced in the Google render being judged. **The check is right; no change is
warranted.**

Second, independent reason the clause is not load-bearing here: the tail clause fires
too. `_fails = (n_out > _budget or n_out == len(ds) or worst_here > TAIL_FACTOR)`
(`verify_google.py:6548`) evaluates to `(2 > 2 = False) or (2 == 2 = True) or
(5.67 > 2.0 = True)`. Removing `n_out == len(ds)` would leave these three at 41/42
unchanged, failing on `worst_here > TAIL_FACTOR`.

## 1. How `pairs`, `ds` and `n_out` are built

`runs()` (`verify_google.py:242`) is "Every text span on a page"; `s_runs` is built
from it at `:5340`. `pairs` is built only from runs the matcher paired
(`:6426-6427`):

    6426|        matched += 1
    6427|        pairs.append((r, g))

`flat` / `flat_src` is the upright source population (`:6503`, `:6526`), and `ds` is
built from **`pairs`**, filtered by page and by membership in `flat` (`:6528`):

    6526|        flat_src = [r for r in s_runs
    6527|                    if r["page"] == pg and (r["page"], r["ry"], r["text"]) in flat]
    6528|        ds = [(g["roy"] - r["roy"], r["size"]) for r, g in pairs
    6529|              if r["page"] == pg and (r["page"], r["ry"], r["text"]) in flat]

So the population of `ds` is **the matched upright runs on the page, not every upright
source run**. `flat_src` is used only to decide whether to skip the page (`:6538`) and
whether an empty `ds` is a lost page (`:6539`); it never enters `n_out`, `_budget` or
`len(ds)`:

    6542|        n_out = sum(1 for d, sz in ds if abs(d) > _tol(sz))
    6547|        _budget = max(2, -(-len(ds) * 5 // 100))
    6548|        _fails = (n_out > _budget or n_out == len(ds) or worst_here > TAIL_FACTOR)

`_tol` at `:6506-6507` is `min(max(0.35 * size, 1.5), 4.5)`; at size 11 that is **3.85 pt**.

Note what constrains `len(ds)` in practice: `17_matched_runs` (`:6442-6443`) requires
`matched >= ceil(0.9 * len(s_runs))`. With `matched = 2` and 17 passing, `len(s_runs)`
cannot exceed 2.

## 2. How many upright source runs the page actually has

The three source PDFs are **not** in the repo (not in `benchmarks/corpus-extra/`), but
they are in the public release asset `pdf-to-word-test-corpus-v3.zip` on the repo's
`corpus-v1` release (`gh release download corpus-v1 --repo kavopdf/app -p
pdf-to-word-test-corpus-v3.zip`). Measured with PyMuPDF on the extracted PDFs:

| document | page | text spans | origins (y) | pitch | size | dir |
|---|---|---:|---|---:|---:|---|
| 413_tagged_pdf_actualtext | 1 (595×842) | **2** | 102.0, 142.0 | 40.0 | 11.0 | (1,0) |
| 414_transparency_softmask | 1 (595×842) | **2** | 282.0, 302.0 | 20.0 | 11.0 | (1,0) |
| 415_inline_images | 1 (595×842) | **2** | 262.0, 282.0 | 20.0 | 11.0 | (1,0) |

415 also carries one image block (bbox 56→176 × 102→222); no other text. Every span is
upright, so `len(s_runs) = len(flat_src) = 2` and `len(ds) = 2` — **`ds` is 100 % of the
page's text, not a subset of it.** `n_out == len(ds)` here is a genuine page-wide
displacement.

Two independent in-repo corroborations that the source holds 2 runs:
- `benchmarks/gverify-lo/415_inline_images.json`: `"17_matched_runs": {"source": 2, "render": 2, "ok": true}`.
- The stored Google records pass 41/42 with only `18_displacement` failing, so
  `17_matched_runs` passed with `matched = 2`; by `:6443` that forces `len(s_runs) <= 2`,
  and `ds` non-empty forces `len(s_runs) >= 2`.

The displacement itself is a real property of the Google render, not a matching artefact:
the two out-runs' text is the two source spans verbatim, and the two dy values differ by
exactly **12.00 pt** (9.82 vs 21.82), i.e. the render's line pitch is 12 pt larger than
the source's (40→52 pt on 413, 20→32 pt on 414/415). The committed probe `.docx` for 415
declares `<w:spacing w:before="387" w:line="13" w:lineRule="exact"/>` (20.0 pt pitch) and
`<w:pgMar w:top="5230"/>` (261.5 pt) against a source first text top of 250.18 pt; the
LibreOffice record for the same `.docx` reads `med_dy 0.1, worst_dy 0.1, 42/42` — the
document is faithful to a renderer that honours `lineRule="exact"`, and Google lays it
9.82 / 21.82 pt low. That is text a reader sees in the wrong place in the render under
test, which is what 18_displacement judges.

## 3. Precedent in tools/p2w-bench/FINDINGS/

Yes, and it is explicit — and it does **not** conclude false positive.

- `18DIS-POPULATION-AND-DENOMINATOR-22DEC-agent.md` is about exactly this clause. It
  states that `ds` is built from `pairs`, that `n` is "a match count, not the page's
  upright run count", and that "Clause 2 (`n_out == len(ds)`) then carries no minimum
  population at all" — with a *synthetic* construction (a two-run page both 2.2 pt low at
  6 pt type fails; the same 2.2 pt on 2 runs of 20 passes). Its conclusion is a
  measurement instruction, not a defect verdict: "Before any change to the check, measure
  how many of the 217 fail 18 with `n_out == len(ds)` on a page carrying fewer than five
  matched runs", and an instrument change re-stamps every verdict so it needs a full
  corpus re-measure.
- `18_dA-02-18clauses-28NOV-relay.md` proves from the code that clause B is subsumed by
  clause A for every page with `n >= 3`, so clause B "can only *decide* a page carrying 1
  or 2 matched upright runs" — the case these three documents are in.
- `28DEC-AGENT-18_DISPLACEMENT-NO-UNTRIED-GOOGLE-SAFE-LEVER-ON-THE-53-SOLO-DOCS-28DEC-agent.md`
  records that of the 53 solo documents, "3 more fail on the `every_run_out` clause with
  only 2 runs matched (`413`, `414`, `415`)" — these three are the whole population.
- `22DEC-ADVERSARIAL-REVIEW-...-22DEC-agent.md` already noted on 415 that both clauses
  fire: "`n_out == len(ds)` → the 'every run out' clause fires, and `9.82 / 3.85 = 2.55 >
  2.0` → the tail clause fires."
- `18-displacement-FIVE-ZERO-RUNS-DIAGNOSIS-01DEC.md` (the uniform-shift audit) says of
  the clause's two historical witnesses (36_embedded_subset_font,
  74_balance_sheet_indented_subitems) that both now pass at HEAD: "**no document in the
  committed store is currently proven to be an instrument false-fail.**"

## 4. Is the clause ever the sole decider in the committed store?

Scanned all 244 records in `benchmarks/gverify/` (561 pages in `displacement.pages`):

- pages failing on `every_run_out` **alone** (i.e. with `n_out <= budget` and
  `worst_over_tolerance <= 2.0`): **0**.
- pages with `every_run_out` and `runs <= 2`: **6** — 411_nested_xobject_transforms
  (7.61), 413 (5.67), 414 (5.67), 415 (5.67), 400_comic_page_speech_bubbles (4.17),
  331_pid_diagram (4.56). All 6 also fail `worst_here > TAIL_FACTOR` independently.

So on the committed evidence the clause does not change any verdict on its own, and on
the three documents in question the matched set is the whole page.

## 5. What a change would look like, and why it is not warranted

If a thin-match false positive were ever proved, the narrowest hardening would be to
require the whole upright population before calling a block move — `n_out == len(ds) and
len(ds) == len(flat_src)` (i.e. only when every upright source run on the page matched).
That would leave every real displacement untouched (the count clause and the tail clause
are unchanged) and would only drop the clause where the match set is provably thinner
than the page. **On this evidence it should not be made:** it fixes nothing in the store
(0 pages change verdict), and these three documents fail on the tail clause regardless.
