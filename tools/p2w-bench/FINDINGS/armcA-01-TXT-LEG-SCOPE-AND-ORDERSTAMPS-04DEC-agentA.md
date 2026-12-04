# ARMC-01 — the .txt leg, `DocxWriter.java`, and the smallest rule that is actually safe

**04 Dec 2026 · analysis only (no corpus pass, no build, no commit) · HEAD `ec3bb7f` (`ec3bb7f27bffa4d4a640248c2c3a1f46a0c1daf6`, clean tree) · engine `txt 6c932780c45671c4 / docx e2e92d44fae74de4`, both matching `tools/p2w-bench/txt/ENGINE-STAMP.json`**

Everything below is read from the code at that commit, plus experiments run in throwaway copies of
the clone. The only file written inside the repository is this one.

---

## The answer, in one paragraph

The two legs are fingerprinted by the same function, `regress.py:engine_fingerprint(fmt)`
(`regress.py:108-121`), which sha256s `name + bytes` of every `*.java` in the engine directory and
keeps 16 hex. The **docx** leg skips exactly one file, `TxtWriter.java` (`DOCX_EXCLUDES`,
`regress.py:105`); the **txt** leg skips nothing, so `DocxWriter.java` is inside it. The claim
"`DocxWriter.java` cannot influence any `.txt` output" is **false as a statement about the file** and
**true as a statement about `DocxWriter.write()` and everything it calls**: thirteen members of that
file (`orderStamps`, `stampFrames`, `frameOfLine`, `frameOf`, `blockTop`, `mergedFrame`, `sameStamp`,
`mirrored`, `rectCorners`, `rectCentre`, `rectAxis`, `rectDiag`, `rectArea`) plus the nested class
`Shape` and the class's own constants are reachable from the `.txt` path, through
`ReadingOrder.apply()` — and neutering `orderStamps` was *measured* to move 11 of 214 `.txt` files
(02 Dec). So a **file-level** exclusion is unsafe, and a **method-name table** (what `scope.py`
already is) is a claim rather than a proof. The smallest *correct* change is to stop fingerprinting
the whole file and fingerprint instead the part of `DocxWriter.java` that the `.txt` can be a
function of: every field, every static initialiser, every nested class, and the bodies of the
members reachable from what other engine files call, with a mutation guard and a fail-safe to the
whole file. That is a ~90-line addition to `regress.py`, it costs **one** re-base of the txt stamp
(2.5 minutes, already measured), and it never widens the gate — every projection doubt falls back to
hashing the whole file. The alternative that is cheapest today — re-measuring the `.txt` leg — is
**2 engine-side slices, ~4.5 minutes for 244 documents**, and that is what Q4 gives in full.

**One correction to the brief's premise, up front.** At this HEAD the Arm C hunk does *not* reach
the txt leg: `scope.py` prints `scope: docx` and `regress.py` prints
`txt: out of scope - scope.py proved this change cannot move it`, because the hunk's line resolves
to `DocxWriter.cellParasTw`, which the table maps to `docx` (`scope.py:120-141`). It resolves that
way **by accident** — see §3.3. The txt refusal the brief describes is real and reproduces exactly
as described for any `DocxWriter.java` hunk that `scope.py` cannot attribute (measured below: one
comment added inside `DocxWriter.table()` at line 7100 →
`scope: BOTH formats` → `ENGINE CHANGED (txt): table measured on 6c932780c45671c4, the tree is
05490ae11af71fd3 / An unmeasured change is not a pass.`). So the question is the right question; only
the identity of the hunk that trips it is different.

---

## 1. Exactly how the engine fingerprint is computed, per leg

### 1.1 The one function

`regress.py:105-121`:

```python
DOCX_EXCLUDES = ("TxtWriter.java",)


def engine_fingerprint(fmt=None):
    """A hash of the engine sources, so a table can say which engine produced it."""
    h = hashlib.sha256()
    if not os.path.isdir(ENGINE_DIR):
        return "NO-ENGINE-DIR"
    for name in sorted(os.listdir(ENGINE_DIR)):
        if not name.endswith(".java"):
            continue
        if fmt == "docx" and name in DOCX_EXCLUDES:
            continue
        h.update(name.encode())
        with open(os.path.join(ENGINE_DIR, name), "rb") as f:
            h.update(f.read())
    return h.hexdigest()[:16]
```

`ENGINE_DIR` is `app/src/main/java/com/kavopdf/app/engine` (`regress.py:50`). The directory holds
**11** files: `Diag, DocxWriter, NormStore, PdfEngine, PdfRepair, PdfSigner, PdfToWord,
ReadingOrder, SoftMaskAlpha, Stalls, TxtWriter`.

| leg | call | files hashed | count |
|:--|:--|:--|:--|
| docx | `engine_fingerprint("docx")` | all 11 **except `TxtWriter.java`** | 10 |
| txt | `engine_fingerprint("txt")` — and `engine_fingerprint()` with no argument, which is the same thing | **all 11**, including `TxtWriter.java` *and* `DocxWriter.java` | 11 |

Nothing else is excluded on either side. The reason `TxtWriter.java` is out of the docx leg is
written at `regress.py:92-104`; the reason `DocxWriter.java` is *in* the txt leg is written at
`regress.py:102-104`:

```
# So the docx fingerprint leaves TxtWriter.java out. Nothing else is excluded: DocxWriter.java stays
# in the txt fingerprint, because DocxWriter.orderStamps() reorders page.blocks and TxtWriter walks
# them - the one place a docx-side method can move the .txt.
```

### 1.2 Where each fingerprint is used

- `stamp(scope)` (`regress.py:541-587`) writes `rec[f] = engine_fingerprint(f)` for every format in
  scope — so `ENGINE-STAMP.json` carries a **different** hash per format
  (`{"txt": "6c932780c45671c4", "docx": "e2e92d44fae74de4"}` in the tree today).
- `check()` (`regress.py:603-659`) compares, per format, the stamp against the tree:

  ```python
  645        strict = not scope
  646        for f in ("docx", "txt"):
  647            if not strict and f not in scope:
  648                print("  %s: out of scope - scope.py proved this change cannot move it" % f)
  649                continue
  650            was = st.get(f)
  651            fp = engine_fingerprint(f)
  ...
  656            elif was != fp:
  657                print("  ENGINE CHANGED (%s): table measured on %s, the tree is %s" % (f, was, fp))
  658                print("             An unmeasured change is not a pass. Re-measure, then --stamp.")
  ```

  This is the refusal in the brief: line 657 with `f == "txt"`.
- The escape is `regress.py:645-649` — a format **not in `scope`** is skipped entirely. There is no
  escape keyed on *why* the fingerprint moved; the only lever is `scope`, which comes from
  `scope.py`'s `METHOD_FORMAT` table (`scope.py:41-141`) via `scope_of_change()`
  (`regress.py:589-600`).
- `docx_regressions()` and `txt_regressions()` (`regress.py:467-478`) run regardless of scope, so
  skipping the *stamp* check never skips the *table* check.

### 1.3 The same idea exists in three other places, and they were left alone

Worth knowing before changing the rule: the "engine identity" is re-implemented, whole-file, in
`restamp_txt.py:41-69` (`_stamp_engine()` — writes `STATE-TXT.json`'s `engine`),
`report.py:626-660` and `gverify.py:174/426` (they compare each result's `engine` against
`/scratch/work/p2w/.stamp`), and `regress.py:518-539` (`_measured_on_this_tree()` uses a *different*
identity again: `head + sha1(engine diff)`). Only `regress.py`'s stamp comparison is the commit
gate, so a change there is sufficient to unblock a commit; the other three will keep calling a
DocxWriter-only tree "another engine" in their *reports*, which is a visibility wart, not a refusal.
That is stated so nobody is surprised by `report.py` afterwards.

---

## 2. Is "`DocxWriter.java` cannot influence any `.txt` output" true?

**As written, about the file: no.** **About `DocxWriter.write()` and everything it calls: yes, and
provably.** The distinction is the whole of Q3.

### 2.1 Which class writes a `.txt`, and does it know `DocxWriter`?

One writer, one call path:

```
TxtWriter.java:59        public static void write(PdfToWord.Result result, File out) throws IOException
PdfToWord.java:10145     public static void writeTxt(Result result, File out) throws IOException
PdfToWord.java:10146         TxtWriter.write(result, out);
```

`TxtWriter.java` imports nothing from the engine at all — `java.io.File`, `java.io.IOException`,
`java.util.{ArrayList, Collections, List, Map, TreeMap}` (`TxtWriter.java:3-9`) — and the identifier
`DocxWriter` does not appear anywhere in the file:

```
$ grep -n DocxWriter app/src/main/java/com/kavopdf/app/engine/TxtWriter.java
(no output)
```

`TxtWriter`'s own class comment states the contract (`TxtWriter.java:17-23`): "Everything here is
read from the numbers `buildPara` and `buildTables` already kept, and nothing here writes back to the
model."

So: **no `.txt` writer imports or calls `DocxWriter`.** A `.txt` can only be moved by
`DocxWriter` *mutating the model* that `TxtWriter` then walks.

### 2.2 Does `DocxWriter` mutate the model?

- `DocxWriter.write(...)` (`DocxWriter.java:731-769`) reads `result`, builds XML strings into a
  `StringBuilder`, and writes zip entries. There is no assignment to any field of a `PdfToWord`
  object and no mutator call on one. The only list mutations reachable from it are on `ctx.media`
  (its own private `Ctx`), e.g. `DocxWriter.java:768-770`. `txt_gate.py:71-73` says the same thing
  independently: *"Note it is that method and not the file: DocxWriter.write() has zero mutation
  sites."*
- **But `orderStamps` mutates the model**, and it lives in this file — `DocxWriter.java:5104`,
  with `blocks.removeAll(stamps);` at `5133` and `blocks.add(at, p);` at `5147`. Its own comment
  records the consequence (`DocxWriter.java:5119-5125`):

  ```
  // ... That reorders
  // page.blocks itself, which both outputs read: on 318 and 60 the seal's
  // block moved from the end of the sheet to the middle of it and the .txt
  // changed with it (318: 81 -> 90 lines).
  ```

- It is no longer called *from* `DocxWriter.write()`; it is called from `ReadingOrder.apply()`
  (`ReadingOrder.java:51-65`):

  ```
  ReadingOrder.java:60     DocxWriter.stampFrames(outlines);
  ReadingOrder.java:61     DocxWriter.orderStamps(page, outlines);
  ```

  and `grep -rn orderStamps app/src/main/java` returns only the definition (`DocxWriter.java:5104`),
  two comments, and that one call site. The harness calls `ReadingOrder.apply(r)` **before either
  writer** (`tools/engine-verify/ConvertAll.java:148-151`), then `DocxWriter.write` (`:159-161`),
  then `PdfToWord.writeTxt` (`:163`).

### 2.3 The measurements that settle it

| claim | evidence |
|:--|:--|
| a method in `DocxWriter.java` shapes the `.txt` | neutering `orderStamps` (`if (true) return;`) changed **11 of 214** `.txt` files — `FINDINGS/02DEC-ARM-C-MEASURED-ON-TODAYS-TREE-58-BETTER-9-WORSE-txt-leg-SETTLED-1005-fixer.md:63-66` |
| the `.docx` write itself does not shape the `.txt` | `check-writer-independence.py:1-30`: converts the corpus twice in one build (`ConvertAll` vs `ConvertAll -Dp2w.noDocx=true`) and fails if any `.txt` differs; before the `ReadingOrder` fix 11 of 211 differed, after it none do. The javadoc of `ReadingOrder.java:26-35` records the same measurement. |
| an Arm C-shaped edit moves no `.txt` byte | `FINDINGS/ARM-C-TXT-LEG-PROVEN-BY-BYTES-02DEC-fixer.md:37-52` — `74_balance_sheet_indented_subitems`, HEAD vs arm C: `.txt` md5 identical, 30 of 30 cells changed in `w:before` only |
| a whole-corpus re-measure of the `.txt` under arm C moved nothing | `FINDINGS/02DEC-ARM-C-MEASURED...md:74-84` — 214 scored, `0 newly clean, 0 newly failing, 214 unchanged`, `RANKING-TXT.csv` byte-identical |

**Verdict.** The premise is right about `write()` and wrong about the file. `DocxWriter.java` holds a
**13-member, model-mutating island** (`orderStamps`, `stampFrames`, `frameOfLine`, `frameOf`,
`blockTop`, `mergedFrame`, `sameStamp`, `mirrored`, `rectCorners`, `rectCentre`, `rectAxis`,
`rectDiag`, `rectArea`) plus the nested `Shape` class and the constants they read; everything else in
the file cannot reach a `.txt` byte. A rule that treats the file as one thing is therefore wrong in
one direction or the other, whichever way it is written.

---

## 3. The smallest correct change

### 3.1 What is *not* safe (and why a one-liner is not available)

The obvious one-liner is

```python
DOCX_EXCLUDES = ("TxtWriter.java", "DocxWriter.java")     # WRONG
```

That makes the txt fingerprint blind to `orderStamps`, `frameOfLine`, `blockTop`, `stampFrames` and
`Shape` — the exact code measured to move 11 of 214 `.txt` files (§2.3). A commit editing those would
then be stamped `txt: unchanged`, `regress.py` would print "the table matches this engine", and an
unmeasured `.txt` change would land. That is the failure mode the gate exists to prevent, so this is
refused.

The second one-liner is a `scope.py` table entry:

```python
"DocxWriter.table": "docx",        # makes this hunk scope to docx and skips the txt stamp
```

It works, and it is not a *weakening* (a `docx` entry only ever narrows what is checked, so the risk
is a wrong entry, not a gap in the mechanism). But it is a **claim about a method name**, it has to be
re-made for every docx-only method in a 7 849-line file, and it leaves the structural bug in place
(§3.3). It is the right stopgap for one commit, not the right rule.

### 3.2 The rule that is correct: fingerprint the `.txt`-reachable part of the file

The txt fingerprint should hash what the `.txt` can be a function of, not a file that happens to
contain it:

1. **every field, static initialiser and nested class** of `DocxWriter.java` (so a constant, or
   `Shape`, or `Frame` can never move unnoticed), and
2. **the bodies of the members reachable from the methods other engine files call** — which is
   exactly `ReadingOrder.apply()`'s two calls into `DocxWriter` and their transitive callees, and
3. **any member whose body writes a model field or mutates a model list**, whatever the call graph
   says (so a future edit that adds `page.blocks.sort(...)` inside `table()` is caught), and
4. **the whole file on any doubt**: unbalanced braces, an unreadable member list, an empty closure.

Every one of those guards fails *towards* hashing more, so the rule can only make the gate stricter
than today — never looser. That is the property a rule has to have to be allowed near this gate.

The diff against `regress.py` at `ec3bb7f` (also saved beside this file as
`ARMC-01-TXT-LEG-SCOPE-A.patch`):

```diff
--- a/tools/p2w-bench/regress.py
+++ b/tools/p2w-bench/regress.py
@@ -35,7 +35,7 @@
 """
-import argparse, csv, hashlib, json, os, subprocess, sys
+import argparse, csv, hashlib, json, os, re, subprocess, sys

@@ -102,6 +102,96 @@
 DOCX_EXCLUDES = ("TxtWriter.java",)
+TXT_PROJECTS = ("DocxWriter.java",)
+
+# (long comment: why the txt fingerprint is the projection, not the file)
+#
+# Fields of the model the .txt is built from. A member that writes any of them can move a .txt byte.
+_MODEL_WRITE = re.compile(
+    r"\.(blocks|boxes|runs|paras|glyphs|cols|rows|lines|spans|cells|text|top|left|right|bottom"
+    r"|width|height|size|heading|align|indent|bullet|stamp|rotated|ring|column|lineX|lineY)\s*=[^=]"
+    r"|\b(blocks|boxes|runs|paras|glyphs|cols|rows|lines|spans|cells)\s*\.\s*"
+    r"(add|addAll|remove|removeAll|removeIf|clear|set|sort)\s*\(")
+_MEMBER_HEAD = re.compile(r"(\w+)\s*\([^;{}]*\)\s*(?:throws[\w\s.,]+)?\s*$")
+
+
+def _mask_literals(src):
+    """Same-length copy with comments and string/char literals blanked, so braces can be counted."""
+    ...                                   # (comment, string and char scanning; blanks, never shifts)
+
+
+def _members(src):
+    """[(name, start, end)] for every depth-1 method body; None when the braces do not balance."""
+    ...                                   # (brace-counting scan over _mask_literals(src))
+
+
+def txt_reachable_part(path):
+    """The bytes of a DocxWriter-like file that can reach a .txt byte. Whole file on any doubt."""
+    try:
+        src = open(path, encoding="utf-8", errors="replace").read()
+        ms = _members(src)
+        if not ms:
+            return src
+        names = {n for n, _, _ in ms}
+        roots = set()
+        for other in sorted(os.listdir(os.path.dirname(path))):
+            if not other.endswith(".java") or os.path.join(os.path.dirname(path), other) == path:
+                continue
+            text = _mask_literals(open(os.path.join(os.path.dirname(path), other),
+                                       encoding="utf-8", errors="replace").read())
+            roots |= set(re.findall(r"\bDocxWriter\.(\w+)\s*\(", text))
+        clean = _mask_literals(src)
+        calls = {n: {t for t in re.findall(r"(?<![.\w])(\w+)\s*\(", clean[s:e]) if t in names}
+                 for n, s, e in ms}
+        reach, stack = set(), [r for r in roots if r in names]
+        while stack:
+            n = stack.pop()
+            if n in reach:
+                continue
+            reach.add(n)
+            stack.extend(calls[n])
+        if not reach:
+            return src
+        out, prev = [], 0
+        for n, s, e in ms:
+            if n in reach or _MODEL_WRITE.search(clean[s:e]):
+                continue
+            out.append(src[prev:s])
+            out.append("/*txt-projection: body of %s() omitted*/\n" % n)
+            prev = e
+        out.append(src[prev:])
+        return "".join(out)
+    except Exception:
+        try:
+            return open(path, encoding="utf-8", errors="replace").read()
+        except Exception:
+            return ""
@@ engine_fingerprint
         h.update(name.encode())
+        if fmt == "txt" and name in TXT_PROJECTS:
+            h.update(txt_reachable_part(os.path.join(ENGINE_DIR, name)).encode("utf-8"))
+            continue
         with open(os.path.join(ENGINE_DIR, name), "rb") as f:
             h.update(f.read())
```

**This excerpt is abridged** — the two scanner bodies and the `_MODEL_WRITE` pattern are elided
above. The full, compilable, `git apply --check`-clean patch (165 lines) is
`FINDINGS/ARMC-01-TXT-LEG-SCOPE-A.patch` next to this file, and it is the one that was measured in
§3.3.

What the closure actually is on today's tree (computed, not asserted): **13 of 148 members**.

```
orderStamps, stampFrames, frameOfLine, frameOf, blockTop, mergedFrame, sameStamp,
mirrored, rectCorners, rectCentre, rectAxis, rectDiag, rectArea
```

`table`, `cellParasTw`, `documentXml`, `pageBody`, `write`, `put` and the other 130 are **out** — as
they should be.

### 3.3 Measured behaviour of the rule (throwaway copies of the clone)

| edit to `DocxWriter.java` | txt fingerprint | correct? |
|:--|:--|:--|
| none (HEAD) | `6dae9113502fe4d5` (new scheme's base) | — |
| **Arm C hunk** (`if (false && vspan <= 1 ...)` at 7011) | `6dae9113502fe4d5` — **unchanged** | yes: no `.txt` byte can move |
| one comment added inside `table()` at line 7100 | unchanged | yes |
| `cellBeforeTw = rowHeightTw + 0` inside `table()` | unchanged | yes |
| `orderStamps` neutered (`if (true) return;`) | `d8caf0c7515ba70b` — **changed** | yes: measured to move 11 `.txt` |
| `frameOfLine(...)` touched | `fa3b453c1b70ae23` — **changed** | yes |
| class constant `LINE_BASE = 0.8f -> 0.81f` | `c6daf986eca6963d` — **changed** | yes: fields always hashed |
| a field added to the nested `Shape` class | `77ee4f7d2d9966a1` — **changed** | yes: nested classes always hashed |
| an omitted member gains `...blocks.clear()` | `f9003071c21c3544` — **changed** | yes: mutation guard re-includes it |
| an omitted member gains `ctx.media.add(null)` | unchanged | yes: `ctx` is the writer's own, not the model |

End to end, with the patch applied and the txt stamp re-based once to `6dae9113502fe4d5`:

```
  scope of the change: docx, txt   (scope.py: both)      <- worst case: scope.py cannot attribute
  ENGINE CHANGED (docx): table measured on e2e92d44fae74de4, the tree is d1f7c87e1e76f833
  docx: no document got worse, and no new one joined the debt
  txt : no document worse than baseline                  <- the txt leg is satisfied by the rule
  REFUSED.  (the docx stamp only - correct: arm C's .docx table must be measured)
```

### 3.4 The cost of adopting it

Changing the fingerprint function re-bases the txt stamp **once**: `6c932780c45671c4 ->
6dae9113502fe4d5` on today's tree. The docx fingerprint is untouched (`e2e92d44fae74de4` before and
after), so the docx table keeps its stamp. After that one re-base, a `DocxWriter`-only edit costs
**nothing** on the txt leg — forever, without a table entry and without a corpus pass.

The re-base is done exactly as §4 describes (one `.txt` re-measure), because a stamp must never be
written without a measurement — `stamp()` refuses it (`regress.py:541-587`) and it should.

### 3.5 The stopgap, if the patch is too big for this slot

Two small changes, both defensible, neither a weakening:

```python
# scope.py, METHOD_FORMAT — the hunk is inside table(), which is docx-only
"DocxWriter.table": "docx",
```

plus making `method_at()` brace-aware, because it currently matches **call sites**. Proof: for the
Arm C hunk at line 7011, `method_at()` returns `cellParasTw` from a scan that stopped on

```
DocxWriter.java:6636      cellParasTw(t, r, q, recutTopPt, rowLineTw));
```

which is a *call* 375 lines above the edit; the true enclosing method is
`DocxWriter.java:6011  private static void table(StringBuilder sb, PdfToWord.Table t, Ctx ctx)`.
The table entry `"DocxWriter.cellParasTw"` (`scope.py:120-141`) therefore works today by accident —
and it fails for any hunk in `table()` more than 400 lines below line 6636, and for every other
`DocxWriter` method not in the table. Measured: a one-line comment at 7100 gives

```
  scope: BOTH formats
    DocxWriter.java: change in an unrecognised method -> both (cannot scope)
  ENGINE CHANGED (txt): table measured on 6c932780c45671c4, the tree is 05490ae11af71fd3
             An unmeasured change is not a pass. Re-measure, then --stamp.
```

which is the brief's refusal, reproduced.

---

## 4. If the rule is not adopted: re-measuring the `.txt` leg

The `.txt` leg is cheap precisely because it never renders anything: `restamp_txt.py` scores in
process (`restamp_txt.py:196-215`, `v.compare(pdf, txt)`), and the corpus conversion can skip the
`.docx` write entirely (`-Dp2w.noDocx=true`, `ConvertAll.java:155-162`). Note the asymmetry with the
`.docx` leg, which is what `score-slice.py` drives: `score-slice.py:1-40` runs
`benchmarks/p2w.py --budget` for the `.docx` scores (~43 minutes for the corpus). Nothing in that
tool measures a `.txt`.

**Documents: 244.** `tools/p2w-bench/txt/RANKING-TXT.csv` holds 244 rows; `regress.py`'s own lo-leg
line in the run above says "244 rows on other engines".

### Commands, in order

```bash
cd <clone>

# 1. build the engine from the working tree (arm C applied)
tools/p2w-bench/build-engine.sh                                   # measured 36-41 s

# 2. regenerate every .txt with THAT engine, without paying for the .docx write
java -Dp2w.noDocx=true -cp tools/engine-verify/out:tools/engine-verify/libs/* \
     ConvertAll /scratch/work/p2w/corpus /scratch/work/p2w/out

# 3. score them, in slices that fit one 290 s call (resumable; re-run until "to do: 0")
python3 tools/p2w-bench/restamp_txt.py --run --budget 260
python3 tools/p2w-bench/restamp_txt.py --run --budget 260

# 4. look at what moved, then publish
python3 tools/p2w-bench/restamp_txt.py --report
python3 tools/p2w-bench/restamp_txt.py --apply        # writes RANKING-TXT.csv + STATE-TXT.json

# 5. stamp and gate
python3 tools/p2w-bench/regress.py --stamp --only txt
python3 tools/p2w-bench/regress.py --check
```

If the whole-corpus `.docx` is being rebuilt anyway, step 2 is just
`python3 tools/p2w-bench/corpus-convert.py --force -j 6` (measured 1.3 min for 214, `03DEC-T12`
finding) and step 3 is unchanged.

### Measured cost (this is measurement, not estimate — each line is a recorded run)

| step | measurement | where |
|:--|:--|:--|
| `build-engine.sh` | 36 s / 41 s / 39 s | `FINDINGS/03DEC-T12-...md:24`, `FINDINGS/ARM-C-TXT-LEG-PROVEN-BY-BYTES-02DEC-fixer.md:40-41` |
| `.txt`-only conversion of the corpus | **213 `.txt` in 78 s** | `FINDINGS/411-nested-xobject-matrix-1940.md:30` |
| conversion of both formats | 1.3 min for 214, `-j 6` | `FINDINGS/03DEC-T12-PART-A-...md:25` |
| `.txt` scoring (`restamp_txt.py --run`) | **214 scored in 147 s**; 214 in 46 s; 213 in 47 s; 213 in 34 s | `FINDINGS/02DEC-ARM-C-MEASURED...md:78`, `03DEC-T12...md:26`, `00_page_count-MERGE-IN-COLUMN-PAGE-MEASURED-IN-GOOGLE.md:71`, `32_stroke_lines-CARRIER-54-REGRESSIONS-0400-f1x.md:91` |
| `--report` + `--apply` | seconds | `FINDINGS/02DEC-ARM-C-MEASURED...md:79-80` |

**Slices and total, for 244 documents.** Two engine-side slices, both comfortably inside one 300 s
call each:

1. slice 1 — build + convert: ~40 s + 78 s × (244/213) ≈ **2 min**
2. slice 2 — score: 147 s × (244/214) ≈ **2.8 min**
3. `--report`, `--apply`, `--stamp --only txt`, `--check` — seconds, same call as 2

**≈ 4.5-5 minutes of pod time in 2 calls**, plus the stamp/gate. The 02 Dec run that did exactly this
for arm C reported the same figure: *"The re-measure costs 2.5 minutes"*
(`FINDINGS/02DEC-ARM-C-MEASURED...md:84`), at 214 documents.

The numbers in the two extrapolated lines above are scaled from 213/214-document runs, not measured at
244 — everything else in the table is a recorded measurement.

---

## What I ran (reproducible)

```bash
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS      # HEAD ec3bb7f
cp -a CS <sim>                        # every experiment ran in a copy; CS itself untouched
python3 tools/p2w-bench/scope.py      # scope: docx | BOTH formats, per hunk
python3 tools/p2w-bench/regress.py --check
python3 -c "... import scope; scope.method_at('.../DocxWriter.java', 7011)"   # -> cellParasTw
```

Observed, unmodified tree, arm C applied: `scope: docx` /
`txt: out of scope - scope.py proved this change cannot move it` /
`ENGINE CHANGED (docx): table measured on e2e92d44fae74de4, the tree is de6a83d648f899d1`.
Observed, one comment at line 7100: `scope: BOTH formats` / `ENGINE CHANGED (txt): table measured on
6c932780c45671c4, the tree is 05490ae11af71fd3`. The corpus legs printed
`corpus : could not be built (1) - no corpus PDFs found`, which is expected here: no JDK, no corpus,
and no conversion was run, as instructed.

## What would overturn this

- A `.txt` byte that moves when only a *non*-reachable `DocxWriter` member changes — that would mean
  the closure is wrong, and the mutation guard would have to grow.
- A member of the closure reached through a receiver (`x.foo(`) that my call extraction misses,
  where `foo` is a depth-1 member of `DocxWriter` rather than a nested-class method. Today there are
  none (`grep -n "DocxWriter\.[a-zA-Z]*(" DocxWriter.java` is empty, and nested-class bodies are
  never omitted), but a future refactor could create one, and the guard would not see it.
- A `.txt` produced by anything other than `TxtWriter.write` → `PdfToWord.writeTxt`. There is none in
  the tree.

## Open questions

None blocking. Two things I did not do because they were outside this task: no corpus conversion and
no build were run (so the 244-document timings are scaled from recorded 213/214-document runs), and
nothing was committed or modified outside `FINDINGS/`.
