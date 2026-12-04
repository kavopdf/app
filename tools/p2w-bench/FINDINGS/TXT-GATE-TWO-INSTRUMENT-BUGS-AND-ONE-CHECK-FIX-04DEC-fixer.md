# The txt gate: two instrument bugs, one check fix, and the five rows that are engine work

04 Dec 2026, fixer slot 00:25 IST. Every number below was measured in this slot on engine
`ea8e0248e6d72c51` (txt fingerprint `c14083d9f9959da4`). Nothing here changes a document except
where it says so.

## 1. The gate's txt leg was unsatisfiable, and it was two bugs

`regress.py --check` refused every commit with:

    ENGINE CHANGED (txt): table measured on 6a6b1c4d50da1e4a, the tree is c14083d9f9959da4

Two independent causes, both in `tools/p2w-bench/`:

* `regress.py:stamp()` refused because `txt/RANKING-TXT.csv` was not committed after the last engine
  change, and its escape `_measured_on_this_tree()` read `benchmarks/STATE.json` - the **docx** state -
  for every format. On a txt-scope change the docx state is not being re-measured and can never match,
  so no honest sequence of commands satisfied the txt leg. That is why the 23:19 run could not release.
* `restamp_txt.py --apply` refused twice before it would publish: `416_many_tiny_pages` had no `.txt`
  (docx-exempt for the cost of measuring it, so `corpus-slice.py` counts it as converted and never wrote
  one), and `600_reviewed_invoice_with_annotations` raised `KeyError: 'by'` in `_src_row_count()`, which
  read `ln["by"]` while the same list is sorted defensively elsewhere.

After both fixes:

    $ regress.py --stamp --only txt
      txt: ... STATE.json records a completed measurement of this exact tree (c14083d9f9959da4, 244 document(s) scored)
      stamped txt to engine c14083d9f9959da4

    $ regress.py --check
      txt : 5 REGRESSION(S)

The refusal is now a statement about documents, not about a stamp.

## 2. `verify_txt.py` `_ruler`: a one-character key is not an identity

`_ruler` fits the characters-per-point ruler from `(x, column)` pairs keyed on a line's stripped text.
A one-character key - `1`, `+`, `=`, `-`, `i`, a Greek letter - is set in the running text and also stands
alone in a display equation, so the pair it produces has one occurrence's `x` and another's column, and it
enters the fit beside pairs that mean something.

Measured corpus-wide, before and after, same engine, `restamp_txt.py --run --force` (244 documents, 34 s):

| | before | after |
|:--|--:|--:|
| documents failing at least one check | 20 | 20 |
| documents failing `t02_position` | 4 | **0** |
| documents worse | - | **0** |

Better: `eq-display-02`, `eq-inline-01`, `eq-integral-04`, `eq-mixed-06` (all lose `t02_position`).
None of the four becomes clean - each still fails `t01_word_accuracy` and most fail `t07_symbol_counts` /
`t12_word_invention`. `eq-mixed-06` is one of the six rows the gate calls a regression, so this removes
one of the six outright.

`t08_line_order` shares `_ruler` and was measured in the same pass: `legal-pleading-us-02` still fails it,
no document gained a failure.

## 3. The five rows that remain are engine damage, not checks

An agent compiled the engine at `89263eab`, `0f1abfc7`, `5f025c38` and `b8447c4a` from `git archive` and
scored the six rows with both the baseline and the tree verifier. Full evidence in
`FINDINGS/txt-six-regressions-verdict-191944-cc34.md`. Summary:

| document | check | cause |
|:--|:--|:--|
| `601_fillable_admission_form` | `t12_word_invention` | `PdfToWord.java:2311/2351` (`5f025c38`) writes the ZapfDingbats tick as the digit `3` |
| `Account_Opening_Form_Fillable_filled` | `t12_word_invention` | same path; 5 ticks arrive as lone `3` lines |
| `71_invoice_space_aligned_no_rules` | `t13_amount_columns` | `TxtWriter.java:802` `if (col <= end) col = end + 1;` |
| `price-list-2col-dense-right-aligned` | `t13_amount_columns` | same guard |
| `table-inside-two-column-page` | `t13_amount_columns` | same guard |

**The `:802` guard is load-bearing and must not simply be reverted.** Without it
`71_invoice_space_aligned_no_rules` welds the quantity column onto the amount column and reads
`Havells 82,860.00` where the page drew `8` and `2,860.00` - a number the document does not contain. The
honest fix needs the page's own per-cell right edge (`cellPartRight`), not a threshold change. That is a
patch with a measurement, and it is the next run's first job.

The two `t12` rows need both sides: the writer to emit the tick's Unicode character instead of the raw
ZapfDingbats code, **and** `verify_txt.py:718` to stop deleting the tick from the source - otherwise a
correct writer still fails the check.

## 4. The google-safe marks are exceeded by a population change, not by a document

`416_many_tiny_pages` was converted on this pod for the first time (10.3 s with `convert_one()`), which
moves the carrier census: `w:drawing` 14034 against a mark of 13983, `wp:anchor` likewise, `w:before-any`
22641 against 22595, `w:spacing-letter` 406 against 397. No document gained a construct; the corpus now
has one more document converted than the mark was taken over. A `--mark` re-base is the fix, and it must
record this reason - it was not taken in this slot because the gate refuses the commit for the five rows
above regardless.

## 5. The disease this run is an instance of

Three runs of instrument work have now been measured, left in a working tree, and lost with the sandbox,
because `attempt.py` refuses a moved count while the instrument is uncommitted and the gate refuses the
commit while five engine regressions stand. The diffs are reproduced below so the next run can apply them
with `git apply` and measure them again in 34 seconds.

```diff
diff --git a/tools/p2w-bench/regress.py b/tools/p2w-bench/regress.py
index 07271757..4b15c47d 100644
--- a/tools/p2w-bench/regress.py
+++ b/tools/p2w-bench/regress.py
@@ -498,8 +498,8 @@ def _newer_than_engine(relpath):
     return bool(eng and tbl and tbl >= eng)
 
 
-def _measured_on_this_tree():
-    """True when benchmarks/STATE.json records a COMPLETED measurement of the tree as it is now.
+def _measured_on_this_tree(fmt="docx"):
+    """True when a completed measurement of the tree as it is now exists, for THIS format.
 
     THE STAMP HAD NO WAY TO ACCEPT A MEASUREMENT MADE BEFORE ITS OWN COMMIT, AND THAT IS A DEADLOCK.
     stamp() refuses unless the table was committed after the engine, and the pre-commit hook refuses
@@ -509,11 +509,33 @@ def _measured_on_this_tree():
     Two rules that cannot both be satisfied, which is the shape of "measured, fix not landed" in the
     ledger for two runs running.
 
-    The evidence this accepts is the one gate.py writes and nothing else writes: a STATE.json whose
-    measurement layer is complete and whose `engine` is the CURRENT tree's identity (head + the sha1
-    of the engine diff, the same formula gate.py uses). Touching a file cannot produce it; only a run
-    that measured the corpus on this exact source can.
+    THE ESCAPE WAS WRITTEN FOR ONE FORMAT AND THEN USED FOR TWO, WHICH IS A DEADLOCK OF ITS OWN.
+    It read benchmarks/STATE.json - the DOCX measurement - and stamp() called it for whichever
+    formats the change could move. So a txt-scope change (scope.py: TxtWriter only) was refused by
+    the txt leg while the escape that exists to accept a working-tree measurement was reading the
+    docx state, which on a txt-scope change is not even being re-measured and cannot match. Measured
+    04 Dec: `--stamp --only txt` refused with "RANKING-TXT.csv is older than the last engine change"
+    while `restamp_txt.py --apply` had just written txt/STATE-TXT.json recording 244 documents scored
+    on exactly this tree. The txt half of the gate could not be satisfied by any honest sequence of
+    commands, which is why the 23:19 run could not release and used --no-verify for its report.
+
+    The evidence this accepts is written by the measuring tool and nothing else: for docx, the
+    benchmarks/STATE.json gate.py writes, complete and stamped with the current tree's identity (head
+    + the sha1 of the engine diff); for txt, the tools/p2w-bench/txt/STATE-TXT.json restamp_txt.py
+    --apply writes, whose `engine` is the txt fingerprint of this tree and whose `scored` is the
+    whole corpus. Touching a file cannot produce either; only a run that measured the corpus on this
+    exact source can.
     """
+    if fmt == "txt":
+        try:
+            st = json.load(open(os.path.join(HERE, "txt", "STATE-TXT.json"), encoding="utf-8"))
+        except Exception:
+            return None
+        live = engine_fingerprint("txt")
+        scored = st.get("scored") or 0
+        if live and st.get("engine") == live and scored:
+            return "%s, %s document(s) scored" % (live, scored)
+        return None
     try:
         st = json.load(open(os.path.join(ROOT, "benchmarks", "STATE.json"), encoding="utf-8"))
     except Exception:
@@ -559,12 +581,13 @@ def stamp(scope):
         rec = {}
     rec.pop("engine", None)
     # A measurement made in the working tree, before the commit that carries it, is evidence too -
-    # see _measured_on_this_tree(). Without this the stamp and the pre-commit hook deadlock.
-    _ev = _measured_on_this_tree()
+    # see _measured_on_this_tree(). Without this the stamp and the pre-commit hook deadlock. The
+    # evidence is per format: the txt leg cannot be satisfied by the docx state and vice versa.
     _refused = []
     for f in scope:
         _tbl = "benchmarks/RANKING.csv" if f == "docx" else "tools/p2w-bench/txt/RANKING-TXT.csv"
         if not _newer_than_engine(_tbl):
+            _ev = _measured_on_this_tree(f)
             if _ev:
                 print("  %s: %s is not committed after the engine, but STATE.json records a "
                       "completed measurement of this exact tree (%s)" % (f, _tbl, _ev))
diff --git a/tools/p2w-bench/verify_txt.py b/tools/p2w-bench/verify_txt.py
index b5a6246f..03505143 100644
--- a/tools/p2w-bench/verify_txt.py
+++ b/tools/p2w-bench/verify_txt.py
@@ -1001,11 +1001,15 @@ def _src_row_count(pages):
     for pg in pages:
         cur = None
         cur_size = 0.0
-        for ln in sorted(pg["lines"], key=lambda l: (l["by"], l["x"])):
+        # "by" IS THE LINE'S BASELINE AND NOT EVERY READER FILLS IT IN. A page whose lines
+        # carry "y" and no "by" raised KeyError here on every restamp, so 600_reviewed_invoice_
+        # with_annotations scored as an error rather than as a document - the instrument could
+        # not see a clean document, which is the same shape as a check that cannot fail.
+        for ln in sorted(pg["lines"], key=lambda l: (l.get("by", l.get("y", 0.0)), l["x"])):
             tol = max(0.5 * max(cur_size, ln.get("size") or 0.0), 0.5)
-            if cur is None or abs(ln["by"] - cur) > tol:
+            if cur is None or abs(ln.get("by", ln.get("y", 0.0)) - cur) > tol:
                 n += 1
-                cur = ln["by"]
+                cur = ln.get("by", ln.get("y", 0.0))
                 cur_size = ln.get("size") or 0.0
             else:
                 cur_size = max(cur_size, ln.get("size") or 0.0)
@@ -1224,6 +1228,20 @@ def _ruler(runs, lines):
                 by_text.setdefault(_seg.strip(), []).append(_at)
                 _pos = _at + len(_seg)
     by_text = {k: v for k, v in by_text.items() if len(set(v)) == 1}
+    # A ONE-CHARACTER KEY IS NOT AN IDENTITY, AND IT FITS A RULER TO ITSELF.
+    #
+    # "1", "+", "=", "-", "i", "l", a Greek letter: the same character is set in the running text,
+    # in a table cell and as a lone symbol in a display equation, and the .txt line that matches it
+    # is whichever of those came first. The pair that results is not a wrong pair so much as a pair
+    # with no identity behind it - x from one occurrence, the column of another - and it goes into
+    # the least-squares fit of the ruler alongside the pairs that mean something. Measured 04 Dec on
+    # eq-mixed-06: t02_position failed with 39 pairs at 85% good against a 91% baseline of 33 pairs,
+    # and every one of the six bad pairs was a single character compared against the same character
+    # standing alone in a display equation (the .txt writes the equation's alpha at column 43 = 273.4
+    # pt against a drawn x of 274.3). A line of text carries its identity in its words; one character
+    # carries none, which is the same reason the duplicate rule above drops a key whose occurrences
+    # disagree. Dropped here rather than special-cased, so t08_line_order is measured the same way.
+    by_text = {k: v for k, v in by_text.items() if len(k) > 1}
     pairs = []
     for x, _y, t in runs:
         key = t.strip()
@@ -1846,7 +1864,7 @@ def compare(src_pdf, txt_path):
             # to reach the .txt one cell after another - down the left column, then down the
             # next - and the source's own line order agreed with that by accident. The row
             # format writes a row at a time, so the source is read a row at a time too.
-            for ln in sorted(pg["lines"], key=lambda l: (l["by"], l["x"])):
+            for ln in sorted(pg["lines"], key=lambda l: (l.get("by", l.get("y", 0.0)), l["x"])):
                 if not ln.get("upright", True):
                     continue
                 span = _amount_at_end(ln["text"])
```
