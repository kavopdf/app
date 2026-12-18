# THE CONTROL DOES NOT REBUILD — and the three Google refusals are the documents it fails on

**18 Dec 2026, relay slot (claimed 23:12 IST after force-releasing a dead claim).** Class
`00_page_count`, the only row Stage A allows. Engine unchanged at the end: `4c4ab5349244b4f2`,
working tree clean, nothing landed.

---

## 1. The arm this run built, and what it measured

`para()` gave every box of a multi-baseline `Para` its own `<w:p>`. `isRow()` merges a paragraph
whose boxes ALL share one baseline, so a paragraph carrying two lines fell through to the
one-paragraph-per-fragment loop — and a fragment that shares its baseline with the one before it
was charged a whole line box of its own. The arm collected consecutive same-baseline boxes and
emitted each group through the row construct that already exists and is already measured
(`flowRow`: one `<w:p>`, a `w:tab` stop at each fragment's measured x, charged one pitch). The
vertical model is untouched; only the paragraph count per baseline changes.

Measured, on the three Google refusals, on the toolchain:

| | HEAD (as cached) | this pod's HEAD build | the arm |
|---|--:|--:|--:|
| 041122-Account_Opening_Form — Google pages | 12 | **14** | **14** |
| Account_Opening_Form_Fillable_filled — Google pages | 12 | **14** | **14** |
| Prakashan_Print_Fidelity_Handbook — Google pages | 11 | **19** | **19** |
| the same three — LibreOffice pages | 9 / 9 / 10 | 9 / 9 / 10 | 9 / 9 / 10 |

**The arm moved nothing: not one page, in either renderer, in either direction.** Google names
were unique per build (`rg18d` for the arm, `ph18d` for the control), so neither number can be the
other's upload. The arm is therefore *neutral*, not refuted — and a neutral arm is not worth
landing on its own, so it was reverted and the engine is at HEAD.

The paragraph counts show why it could not help: the arm emitted **1452** body+table `<w:p>` on
041122 against the cached document's **1273**, and the control build — same source, same engine
hash, no arm at all — emits **1452** as well. The arm's own paragraph count is a property of the
build, not of the arm.

## 2. What that comparison uncovered, which is the real result

The store's row for `041122-Account_Opening_Form` reads:

    engine 4c4ab5349244b4f2 | docxml eb49bacc… | Google 12 pages, want 9 | at 2026-12-18T11:52

A clean checkout of `main`, engine hash **4c4ab5349244b4f2 — the same value**, `build-engine.sh`,
`ConvertAll` (and `ConvertOne`, and twice, and again after `fonts-fetch.sh`) emits
`docxml 15b405aa…`, 1452 paragraphs. **Same source hash, different document.** Google renders the
fresh build at **14** pages, twice, under two independent names.

`gverify.py --report` says `244 of 244 current on the engine in the tree`. That sentence is true
and it is not evidence, because `_record_current()` (gverify.py:276) answers from ONE quantity:

```python
if _same_engine(d.get("engine"), _engine_now()):
    return True
```

`_engine_now()` hashes the engine's `.java` files. It does not see the pod, the faces, or the
corpus. And the fallback cannot catch it either: `_docxml_sha()` hashes the file **in the cache**,
and the cache is the very file the record was written from — a tautology, not a check.

So the currency rule is: *the source has not changed, therefore the measurement still holds.*
Measured, it does not hold. A row can be stamped current and describe a document this tree does
not produce.

## 3. How far it goes — a tool, and a rate

`tools/p2w-bench/cache-vs-build.py` (new this run) converts a document with the engine in the tree
into a temp directory and compares `word/document.xml` against the cache. It writes nothing outside
its temp directory and never touches the cache.

    the three refusals + 320_balance_sheet_statutory   1 of 4 rebuild; 3 do not
    a random 14 from the corpus                       12 of 14 rebuild; 2 do not

    MOVED 041122-Account_Opening_Form       cache eb49bacc (1273 p)  build 15b405aa (1452 p)
    MOVED Account_Opening_Form_Fillable_filled cache 69cbd546 (1307 p)  build f5c3ef90 (1488 p)
    MOVED Prakashan_Print_Fidelity_Handbook cache 447288bd  (900 p)  build deff649e (1271 p)
    MOVED script-bengali-02                 cache ed74cbcf   (14 p)  build 1131f031   (15 p)
    MOVED 14_stamp_chars_positioned_td      cache 48d6243c   (50 p)  build ffcfc5f5   (51 p)

**All three Google refusals are non-reproducing.** Two of fourteen elsewhere are too, so this is
not a property of the refusals; on that sample it is about one document in seven, which is ~34 of
244 if it holds.

What this costs Stage A: the three refusals are **14 / 14 / 19** on the tree's own build, not
12 / 12 / 11. Every arm measured against 12/12/11 as its control is being asked to close a gap of
5 / 5 / 9 pages while being told it is 3 / 3 / 1, and the store will keep calling that control
current however far the tree moves.

## 4. What is NOT established

* **The mechanism of the divergence is not proved.** Both of this pod's builds are deterministic
  against each other (two runs, identical bytes), and installing the Google faces changed nothing,
  so it is not per-run randomness and not the face inventory. A grouping or ordering step that is
  stable inside one pod and different between pods — an iteration order, an asset build, or a
  corpus PDF that is not byte-stable — is the shape of it. **Do not treat that sentence as a
  diagnosis.** The next run's cheapest discriminator: convert one MOVED document twice on two
  pods, and diff the first differing `<w:p>`.
* **Whether the store's 12/12/11 or the tree's 14/14/19 is "right" is not the question.** The
  source PDF has 9 / 9 / 10 pages. Both builds are refused. The refusal count (3) is right; the
  page numbers beside it are not reproducible.
* The arm was not measured on the full corpus, because the control it would be judged against is
  not reproducible. A full-corpus Google run on a control that cannot be rebuilt measures the
  build, not the arm.

## 5. What the next run should do first

1. `python3 tools/p2w-bench/cache-vs-build.py --all` (~15 min at `--jobs 5`) and record the rate in
   `BLOCKERS.md`. That number decides how much of the store is a claim about bytes nobody can
   produce.
2. Re-measure Google pages for every MOVED document on the tree's own build, and write those rows.
   That is the control Stage A needs; it is not a new class and it changes no verdict by policy.
3. Only then judge a page-count arm.

No detector was silenced, no document exempted, no check loosened, nothing deleted, and the engine
is at HEAD.

---

## 6. Second agent's census: what could make two pods disagree (read-only, no proof)

Every ordering in `DocxWriter`/`PdfToWord` is source-determined and stable *within* a run — the only
identity-hashed map that is ever iterated is `PdfToWord.copyForWrite()`:756, which orders remap calls
and nothing else. So the candidates that can differ between pods are not sort orders:

* **`PdfToWord`:7091–7112, the GC/OOM retry ladder** (`System.gc()` between attempts). This pod has
  1607 MiB. A build that takes a retry branch produces a different document, and nothing in the
  engine hash or the store records which branch ran. **This is the top candidate.**
* **68 `p2w.*` `System.getProperty` switches** (`DocxWriter`:175, 177, 254, 278, 300, 320, 490, 519,
  1631 …; `PdfToWord`:855, 856, 5132–5134, 9335). The cache key includes the flag string, so a
  *recorded* flag would be caught — an *unrecorded* JVM default would not.
* No file-system dependence: no font enumeration, no fontconfig call, no asset-directory read.

Discriminating measurement for the next run: a per-page table of (`lines.size()`, box count,
`<w:p>` count) diffed between two pods. The first page that diverges says whether the line builder
(`toLines`:4151, the `prevY` chain) or the writer's row decision changed. And check the retry ladder's
own log line first — it costs one grep.
