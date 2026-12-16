# 16 DEC (fixer, 11:56 IST) — THE AUTO FLOOR WRITES A LENGTH INTO A FIELD THAT MEANS "HOW MANY LINES"; CLAMPED, IT CLEARS 30.8 OF THE 79 pt ON `300_prescription_rx` AND IS REFUSED BY ONE DOCUMENT

**Stage:** A. **Engine in the tree:** `19282927258e6ed6` (reverted to it, gate PASS).
**Row taken:** `page-count:300_prescription_rx` (attempt 21).
**Verdict:** built, converted, both renderers measured on the whole corpus, **REFUSED by
`regress.py --check` on one document**, engine reverted. A FINDING, not a landed fix.

---

## 1. The state at the claim, read from the tools

```
gverify.py --report | head -4
  183 verified | 11 pass every check offered | 168 fail at least one | 4 refused (page count)
  on the engine in the tree (19282927258e6ed6): google 183 of 183, libreoffice 183 of 244
  refused (page count), both gates: google 4 of 183, libreoffice 0 of 244
```

Those are the records whose **check-code stamp** is current (61 of 244 predate it). The store
itself, read through `gverify.py`'s own `_record_current()`, is the number the work is judged on:

```
benchmarks/gverify/*.json : 244 records, engine 7cef7b3b4a2da27c
  page_count_refused      : 9, every one with docxml == the document this tree emits  (current)
  ok and current          : 222
  stale (bytes moved)     : 13
benchmarks/gverify-lo/*.json : 244 records, 231 current, 0 refused
```

So **Google refuses 9, LibreOffice refuses 0, and `[page-count]` is the only legal row.** That is
what this run took.

## 2. What was read first, and the defect it named

`AUTO-SLACK-ARM-…-16DEC-fixer.md` §4b–§4c measured three separate writer defects on
`300_prescription_rx`, and §4c applied all three to the HEAD `.docx` **by hand** and got **1 Google
page**. None of them was ever implemented in the engine. The largest is 30.8 pt: the `Rx` paragraph.

The `Rx` paragraph is a 26 pt `Heading1` emitted as

```xml
<w:spacing w:before="0" w:after="0" w:line="477" w:lineRule="auto"/>
```

`DocxWriter.spacing()` writes that value in exactly one place — the auto-construct floor:

```java
int lineOut = 240;
if (b < 0) {
    lineOut = (int) Math.max(1L, (long) beforeTw + lineTw);   // <- a LENGTH
    b = 0;
```

`w:line` under `lineRule="auto"` is **240ths of a line**, not twips. The floor is the one branch
that writes the page's drawn *pitch* into it, so a paragraph the page drew at 23.85 pt was declared
as **1.99 lines**. `DocxWriter` already suspects this at `:844` ("spacingTw reads `w:line` as twips
whatever `w:lineRule` says … It is wrong for `lineRule="auto"`"); this is the site where it is wrong
in the direction that costs a page.

## 3. The arm, and what it measured

```java
lineOut = (int) Math.min(240L, Math.max(1L, (long) beforeTw + lineTw));
```

One line is the most a paragraph's own line box may be: anything above it is a gap *between* two
paragraphs, and this writer carries gaps in the next paragraph's `w:before`. The floor may still
shrink a line (that is what it was built for, 08 Dec) — it may not grow one past a single line.

Built, whole corpus converted (engine `97ca5d9b70342b36`), **15 of 244** `.docx` changed.

### 3a. LibreOffice pixel leg — the full 243-document score, published by `rank.py`

| document | HEAD share@5 | arm | delta |
|---|---:|---:|---:|
| `312_affidavit_stamp_paper` | 64.13 | **1.49** | **-62.64** |
| `341_shipping_manifest` | 5.80 | 1.46 | -4.34 |
| `300_prescription_rx` | 4.76 | 3.89 | -0.87 |
| `381_incident_report_timeline` | 1.43 | 0.56 | -0.87 |
| `390_wide_data_appendix` | 4.84 | 4.54 | -0.30 |
| `375_attendance_register` | 2.03 | 1.85 | -0.18 |
| 8 more | | | 0.00 |
| **`newspaper-2col-fullwidth-headline`** | **30.14** | **34.39** | **+4.25** |

**14 better or equal, 1 worse.** `regress.py --check`, full corpus, no sample:

```
  debt ratchet: 1 document(s) move the debt and are NOT justified in this commit
    newspaper-2col-fullwidth-headline        DEEPENED 30.14 -> 34.39
  REFUSED. This commit would land a regression or an unmeasured engine.
  There is no override. Fix the change or revert it.
```

It is exactly one document, and it is the one document this repository already repaired on 15 Dec
(`f09111520`, the band-charge arm) — its three `auto` paragraphs are the display headlines
(`440`, `441`, `521` tw), and clamping them removes leading the page really does draw there. The
winners are the same construct with a different meaning: a **tucked** line, not a leaded one. No
discriminator between the two was found that is not a fitted constant, so no guard was invented.

### 3b. Google leg — measured, not reasoned

`gpage-local.py`, arm and HEAD control uploaded and exported **in the same session**, both exports
kept at `/scratch/work/gpage-local-arm_300.pdf` and `-head_300.pdf`:

| | HEAD | arm | delta |
|---|---:|---:|---:|
| pages | 2 | 2 | 0 |
| `Medicine` header y | 249.8 | **219.0** | **-30.8** |
| `Advice:` y | 343.8 | 313.0 | -30.8 |
| signature y | 778.9 | 748.1 | -30.8 |
| page-2 ink bottom | 41.8 | 41.8 | 0 |

**-30.8 pt is real and it is exactly the declared difference** (477 -> 240 = 0.99 lines of a 31 pt
line), which also settles a question the repository had been arguing both ways: Google **does**
honour an `auto` multiple. The refusal does not close because the page is 79 pt over and page 2's
spill (3 lines, ink to 41.8 pt) is unmoved by this arm alone — consistent with §4c, where all three
defects together were needed for 1 page.

## 4. What this leaves for the next run, with the numbers

`300_prescription_rx` is now **30.8 pt of 79 pt paid, on a measured arm, in one line of code.** The
two defects left are the ones §4b named and this run did not build:

* the two paragraphs that emit a full line in Google and none in LibreOffice (~22 pt) — the
  construct is `w:line="1"/"95"/"108" exact` on an **empty** paragraph whose paragraph mark is
  `sz=2`; Google lays a line for the paragraph mark regardless. The arm the register names is the
  reader-side merge: put that pitch in the *next* element's `w:before` (or the table's first
  `w:trHeight`) so **no line box is declared at all**.
* the UHID cell wrap in Google only (10.4 pt): column 1616 tw = 80.8 pt against a 79.8 pt string.

The clamp is **refuted as a whole-corpus change and worth keeping as a fragment**: any arm that
carries it must also carry `newspaper-2col-fullwidth-headline`'s leading back, or the gate refuses.

## 5. Pipeline notes from this run (not document work)

* **A killed run leaves `.git/index.lock` and `next-index-*.lock`, and every later `git` call —
  including `round.py --heartbeat`'s beacon push — fails with "remove the file manually to
  continue."** Measured twice this run. A beacon that cannot push is a slot that looks dead while it
  is working. `round.py --claim-fixer`/`--heartbeat` should clear a lock older than the process that
  wrote it, or at least say the beacon failed *and why* (it prints only the sentence above).
* **`corpus-slice.py -j 4` and `p2w.py` both OOM on this 1.9 GB pod** at the default JVM heap: the
  JVM sizes itself to host RAM and four of them do not fit. `JAVA_TOOL_OPTIONS=-Xmx600m` with
  `-j 1`/`-j 2` converts the whole corpus in 33-38 s. This is worth a line in `pod-prep.sh`, which
  currently says nothing about it.
* **A full pixel pass is ~10 minutes here, not 43**, when the corpus is already converted: four
  `p2w.py --budget 240` calls took the table from 0 to 243 of 243. The 43-minute figure in
  `score-slice.py`'s header assumes a cold corpus and is what makes every run believe the pixel leg
  is unaffordable.
* **The run clock understated this run by 49 minutes**, and the number to check is the sandbox's
  own. `runclock.py` printed `claimed : 06:15 / elapsed : 6 min` at 06:21Z, while the sandbox
  started at 05:25:58Z and `--claim-fixer` printed `fixer claimed at 10:56` (05:26Z). So the stamp
  `claim()` kept was not the occupancy's first stamp — `_own_claim_first()` returned nothing and
  the code fell through to `time.time()`. This is the defect
  `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md` names, still open, and it is
  the one that makes every report of a long run look like a short one. The honest duration is
  **55 minutes**, measured from the pod's `started_at`, not from `runclock.py`.


## 6. What was not done

* No document became clean; Google still refuses 9 and LibreOffice 0.
* No new class was opened (the pending list blocks it) and `pending.py` was not re-sorted.
* Nothing was deleted, no document was exempted, `PROGRESS.md` was not touched.
