# The two remaining .txt failures — mechanism and whether a TxtWriter change can clear them

Repo: kavopdf/app @ 98dda20 (depth 1), read-only; `git status` clean.
Measured in this sandbox with `tools/p2w-bench/verify_txt.py` against
`benchmarks/corpus-extra/<name>.pdf` and `tools/engine-verify/--help/<name>.txt`.

Reproduced: `eq-inline-01.txt 9/12 applicable, 8 passed, 3 abstained FAIL —
t01_word_accuracy source=100 txt=92.3`.

---

## 1. eq-inline-01 — the 27 characters are dropped in the MODEL, not by TxtWriter

### The exact source-vs-txt difference

- Source tokens 248, txt tokens 241, **lost 19**; **character deficit 27**.
- The 27 missing characters are exactly three whole drawn lines, and nothing else:

| dropped line | where it is on the page |
|---|---|
| `= u2` | PDF line y=179.44, x 424.7–523.2 (after `…gives v2`) |
| `+ 2as, which is` | same line, x 447.1–523.2 |
| `m/k, so a sti\x1ber` | PDF line y=278.67, x 447.4–523.2 (after `T = 2π`) |

The character multiset of those three strings is
`s:4, i:3, a:2, h:2, 2:2, ',':2, e,o,m,t,r,c,'=',u,'/',w,'+',k` = **27** — an exact match to the
measured deficit. No other character is missing.

The remaining 8 of the 19 lost tokens are pure **regrouping** (every character present):
`3πr3` → `πr3` + `3`; `Us` → `U` + `s`; `2kx2.` → `= 1` / `kx2.` / `2`; `2mv2,` → `mv2,` + `2`;
`s−2.` → `s−2` + `.`; `2at2.` → `1at2.` + `2`.

**The .docx is missing the same three lines.** `word/document.xml` contains no `2as`, no `which`,
no `m/k`; paragraph 10 ends `…gives v2` and paragraph 12 begins `convenient`. So this is not a
.txt-writer fault — the text never reaches either writer.

### The mechanism (PdfToWord row-mate claim)

Three lines of `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java`:

- **:6020** `b.mate = true;` — the claim loop marks a same-baseline, other-column line as a row-mate
  of `a` and appends it to `a.rowMates`.
- **:6177** `if (group.size() != 1 || line.rowMates == null) return;` — `addRowMates()` is the only
  place a mate is actually attached, and it runs only for the **first** line of a group.
- **:6107** `if (line.mate) continue;` — the grouping loop skips every mate line.

On this page the claimer (`time t is s = ut +` at y=179.44, and `is U` at y=278.67) was joined to
the paragraph above as a **continuation** through `sameParagraph()`, so it never starts a group;
`addRowMates()` never runs for it; and its mates are skipped at :6107 and written nowhere.
The repo's own instrumented run records exactly this:

```
CLAIM [time t is s = ut +] claims [= u2]
CLAIM [time t is s = ut +] claims [+ 2as, which is]
CLAIM [is U]               claims [m/k, so a sti\x1ber]
MATE-SKIP [= u2] / [+ 2as, which is] / [m/k, so a sti\x1ber]
```
(`FINDINGS/23DEC-THE-ROW-MATE-ARM-IS-INERT-THE-TEXT-IS-LOST-AT-THE-PROSE-BOUNDARY-23DEC-fixer.md`)

TxtWriter has nothing to write: the three lines are absent from `PdfToWord.Result`.

### 3. Writer or check?

**Neither — it is the model.** The check is right: the character deficit is non-zero, so the
regrouping cap at `verify_txt.py:2874` (`if not (src_c - txt_c): lost = 0`) cannot fire and all 19
tokens are charged, giving 92.3. The text really is gone.

### 4. Can a narrow TxtWriter change clear it?

**No.** No change inside `TxtWriter.java` can clear `t01_word_accuracy` on this document — the 27
characters are not in the `Result` the writer receives.

The narrow change that does clear t01 is **PdfToWord.java**, not the writer: record which mates
`addRowMates()` actually attached and make :6107 skip a line only when it is in that set. Measured
(24 Dec, `FINDINGS/24DEC-MATE-ATTACH-RECOVERS-19-TOKENS-…`):

    t01_word_accuracy  92.3 FAIL  ->  100.0 PASS   (all 19 tokens, all 27 characters)

but it was **reverted**, for two reasons that are still live:

1. `t04_structure` then fails — 33 → 36 lines against a drawn-segment ceiling of 34
   (`verify_txt.py:192 MAX_LINE_DRIFT = 1.5`).
2. the docx ratchet refuses: `w:drawing 16` and `wp:anchor 16` against the mark's 15.

---

## 2. Prakashan_Print_Fidelity_Handbook — 57 tokens are boundary disagreements, 5 characters are lost

### The exact source-vs-txt difference

- Source tokens 4001, txt tokens **4051** (the .txt has *more* words than the source), **lost 57**,
  t01 = 98.6.
- Character deficit: **14** before the `dup_chars` subtraction, **5** after
  (`truth_stats['dup_chars']` = 21: f:10, ಾ:4, ے:2, ಯ:1, ಿ:1, ನ:1, ત:1, ب:1).
  The 5 genuinely absent characters are `4`×3, `H`×1, `.`×1.

**56 of the 57 lost tokens have every one of their characters present in the .txt.** Only one
(`লি7পিেতে`) is short of characters. Breakdown:

| class | n | example |
|---|---|---|
| dot-leader runs | 8 | source `.......` (39 dots) → txt 37 dots + a lone `.` line |
| Latin word fused to a leader dot | 7 | `coverage` → `coverage.` |
| Indic / Arabic word split or reordered | 42 | `నమస్కారం`, `ನಮಸಾ್ಕಾರ`, `ਸ4ਤਿ`, `اردوNastaliq`, `العربيةNaskh`, … |

Not a ligature/control-character split: the `fi`/`ff` here are U+001C / U+001B, which
`verify_txt._CTL` strips on **both** sides (`_CTL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")`,
`verify_txt.py:309`). Not a missing glyph: `glyph_truth` reports `unnameable: 0`,
`undeclared_face: []`. Not a column drop.

### The mechanisms

**(a) The dot leader is split by the engine, not the writer.** `toLines` cuts a baseline at
`outlier = Math.max(6f, median * 0.85f)`. The docx carries the identical split: for a 39-dot source
leader `word/document.xml` holds a 1-dot paragraph, a 37-dot paragraph and a 1-dot paragraph.

**(b) TxtWriter welds the lone `.` onto the preceding word** — `TxtWriter.java:254` and `:285-289`:

```java
254:  private static final String BARE_DELIMS = "/:-.,";
285:  if (i > 0 && t.length() == 1 && BARE_DELIMS.indexOf(t.charAt(0)) >= 0) {
286:      int prevEnd = out.length() - 1;   // the '\n' written after the previous line
287:      if (prevEnd > 0 && Character.isLetterOrDigit(out.charAt(prevEnd - 1))) {
288:          out.setLength(prevEnd);       // drop that newline, weld the mark on
289:          out.append(t.charAt(0));
```

Result, in the shipped .txt (lines 64, 70, 87, 102, 108, 114):
`Typography and character coverage.` / `Data graphics.` / `Plates and artwork.` /
`Multiscript setting.` / `Process and specification.` / `Forms, seals and colophon.`
where the source has the bare word and the leader on its own line. This is **txt-only** — the docx
has no `coverage.` at all.

**(c) The 42 Indic/Arabic tokens come from TxtWriter's row rule**, `TxtWriter.java:1521-1523`:

```java
1521:  boolean sameRow = !Float.isNaN(rowY)
1522:          && Math.abs(ly - rowY) <= ROW_TOL * Math.max(rowSize, lsize)
1523:          && pad > rowEnd;
```

A continuation segment whose computed column is at or left of the row's end is forced onto a new
row and a word is cut. Measured: txt line 13 ends `…వణక్కం · నమ` and line 15 begins
`స్కారం · ನಮಸ …` — `నమస్కారం` is cut in two. The docx is cut at the same points.

### 3. Writer or check?

**Mostly the check's all-or-nothing cap.** `verify_txt.py:2874` forgives a token multiset
disagreement only when the character deficit is **exactly zero**:

```python
2871:  src_c = Counter(ch for ch in _CTL.sub("", src_text) if not ch.isspace())
2872:  src_c -= Counter(truth_stats.get("dup_chars") or {})
2873:  txt_c = Counter(ch for ch in _CTL.sub("", txt_text) if not ch.isspace())
2874:  if not (src_c - txt_c):
2875:      lost = 0
```

Prakashan's deficit is 5 (three `4` from `ਸ4ਤਿ` → `ਸ ਤਿ`, one `H` from `ഈ Hരഖ` → `രഖ`, one `.`),
so the cap cannot fire and all 57 boundary disagreements are charged as lost words. The .txt holds
4051 words against the source's 4001. The 7 `coverage`-type losses are genuinely the writer's
(`mergeBareDelims`); the 8 leader splits and the 5 missing characters are the engine's.

### 4. Can a narrow TxtWriter change clear it?

**No.** Threshold: `verify_txt.py:209 MIN_ACCURACY = 99.0` ⇒ lost must be ≤ 40 of 4001.
Simulated on the shipped .txt:

| change | lost | t01 |
|---|---|---|
| head | 57 | 98.6 |
| drop `.` from `BARE_DELIMS` (`TxtWriter.java:254`) | 51 | 98.7 |
| + rebuild the 8 leader runs to their full length | 49 | 98.8 |
| even all 15 TxtWriter-side tokens recovered | 42 | 98.95 → 99.0 at the rounding boundary, and unreachable because the leader split is in `toLines`, not `TxtWriter` |

The only cheap lever is the cap itself: recover the **5** missing characters and `t01` jumps to
100.0 regardless of the 57. But those 5 are engine-side too — the docx has `ਸ ਤਿ` and `രഖ`, not
`ਸ4ਤਿ` / `Hരഖ` — so that is not a TxtWriter change either.

---

## Bottom line

| | eq-inline-01 | Prakashan |
|---|---|---|
| lost tokens / deficit | 19 / 27 chars | 57 / 5 chars (after dup_chars) |
| real loss? | yes — 3 whole lines | no — 56 of 57 tokens have all their characters |
| where | `PdfToWord.java:6020/6107/6177` (row-mate claim) | engine `toLines` leader split + `TxtWriter.java:285` weld + `TxtWriter.java:1523` row split |
| defect in writer or check | neither — the model; the check is right | mostly the check's all-or-nothing cap at `verify_txt.py:2874`; 7 tokens are the writer's |
| narrow TxtWriter change clears t01? | **no** — the characters are not in the `Result` | **no** — best TxtWriter-only outcome is 98.8; needs ≤ 40 lost |

Repo not modified.
