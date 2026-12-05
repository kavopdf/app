# The narrowest Indic guard: one writer, 3 documents, 0 .docx

**05 Dec 2026, agent slot.** Corpus: the 244 PDFs `tools/p2w-bench/corpus-fetch.sh` fetches, all
244 converted by every variant (0 conversion failures). JDK 17 from `jdk-fetch.sh`, engine built by
`build-engine.sh`. Baseline for every number below is the engine in the tree at `c34d5c8` with
`-Dp2w.notext=false -Dp2w.mark=false -Dp2w.markcut=false -Dp2w.weldtxt=false` — i.e. **before**
`FINDINGS/TXT-INDIC-ENGINE.patch` (applied clean, `git apply --check` ok) and before the new guard.

## 0. The answer

**Yes.** A guard that lives in `TxtWriter` and nowhere else removes **all 25** space-inside-a-cluster
defects in the corpus (3 documents: `script-tamil-01`, `script-malayalam-06`,
`Prakashan_Print_Fidelity_Handbook`) and moves **0 of 244** `.docx`. It is not a weaker version of
the shipped patch on this defect — it is a *stronger* one: the engine's `isCombiningMark` guard
leaves 6 of the 25 behind, and this leaves none.

What it does **not** do, and cannot, is the other half of the same cause: the engine patch also
removes 25 spurious **line breaks** inside Tamil words (`t04_structure` 46 → 21). A `TxtWriter` guard
on spaces cannot join two lines. That is the whole of the trade-off, and it is priced in §5.

## 1. The instrument

Three numbers, all reproducible from this report's method (§6):

* **`d1` — the defect.** The count of spaces in the `.txt` that sit *immediately before a combining
  mark* (Unicode category `Mn`/`Mc`/`Me`) and are preceded by a non-space, non-line-break
  character. That is `செ ்ன`, `നമസ ്കാര`, `ನಮಸ ್ಕಾರ`: a word boundary written where the page drew
  a cluster. It needs no reference, so it cannot inherit the reference's own `/ActualText` residue
  (`FINDINGS/TXT-INDIC-ZERO-DEFICIT-04DEC-agent.md` §2A), which is what makes `t01` unusable as the
  primary measure here — see §5.
* **`.txt` moved** — md5 of the file.
* **`.docx` moved** — sha256 over every zip entry's name and bytes, sorted
  (`tools/p2w-bench/docx-content-changed.py`'s `content_hash`). **Raw `.docx` bytes are not a
  usable hash:** two runs of the *same* binary over 9 documents produced 9 raw-byte differences and
  9 identical content hashes, because every zip entry carries the wall clock
  (`FINDINGS/DOCX-NOT-REPRODUCIBLE-30NOV.md`). "Byte-identical" in this report therefore means
  *content*-identical, entry for entry — the strongest statement the format allows.

Baseline `d1` over the 244: **25, on 3 documents** — `script-tamil-01` 17, `script-malayalam-06` 6,
`Prakashan_Print_Fidelity_Handbook` 2. **No other document in the corpus has the defect at all.**
That is the size of the prize, and it is the reason a narrow guard is worth arguing about.

## 2. What each guard fixes, separately (Q1)

All 244 documents, each guard alone, other two off, `weldtxt` off:

| variant | `.txt` moved | `.docx` moved | `d1` residual | documents `d1`→0 |
|---|---:|---:|---:|---:|
| baseline | — | — | **25** | — |
| `notext` (`carriesNoText`, `processTextPosition`) | 10 | 11 | 23 | 1 |
| `mark` (`isCombiningMark` in `textOf`) | 2 | 2 | 6 | 0 |
| `markcut` (`isCombiningMark` in `toLines`) | 8 | 8 | 25 | 0 |
| **all three (the shipped patch)** | **17** | **18** | **0** | **3** |
| **`TxtWriter` only (new)** | **3** | **0** | **0** | **3** |

Per document, `d1`:

| document | base | notext | mark | markcut | shipped | txtwriter |
|---|---:|---:|---:|---:|---:|---:|
| script-tamil-01 | 17 | 17 | 3 | 17 | 0 | **0** |
| script-malayalam-06 | 6 | 6 | 1 | 6 | 0 | **0** |
| Prakashan_Print_Fidelity_Handbook | 2 | **0** | 2 | 2 | 0 | **0** |

**Are they disjoint? Almost, and exactly additively.**

* `notext` and `mark` are disjoint on `.txt`: **∅** overlap, and **∅** on `.docx` too.
* `mark`'s two documents (`tamil`, `malayalam`) are a **subset** of `markcut`'s eight.
* `notext` and `markcut` overlap on one document only: `Prakashan_Print_Fidelity_Handbook`.
* The shipped patch's footprint is exactly the union: 17 `.txt` = |10 ∪ 2 ∪ 8|, 18 `.docx` =
  |11 ∪ 2 ∪ 8|. No guard hides another's cost, and none cancels another's fix.

`notext` is the guard with the worst ratio and it is not close. It fixes **one** document
(`Prakashan`) and moves **10 `.txt` and 11 `.docx`** to do it, because it fires on any glyph that
decodes to nothing readable — which on this corpus is mostly the `fi` ligature of the equation
documents. Its `.txt` changes there are not improvements:

```
eq-display-02   base  "The mass energy equivalence states that a rest mass m is equivalent to ..."
                notext "The massenergy equivalence states that a rest mass m is equivalent to ..."
eq-inline-01    base  "A body moving with constant acceleration a satis es v = u + at ..."
                notext "A body moving with constant acceleration a satises v = u + at ..."
```

The blank glyph *was* the space between two words; keeping it with its advance but no character
welds them. Five `eq-*` documents pay that for a fix that only `Prakashan` needs.

`markcut` fixes no `d1` at all (it moves a *line cut*, not a space) — it is the guard that buys the
25 spurious line breaks on `script-tamil-01` and one on `script-telugu-03`, at 8 `.docx`.

## 3. The 1.5 em bound (Q2)

The bound only exists inside `mark`/`markcut` — and only on one half of each: `prevAdvances`
(`prev.width > prev.size * 0.05`) is not bounded. Parametrised as `-Dp2w.markbound`, `mark`+`markcut`
on, `notext` off, `weldtxt` off, over the 18-document subset:

| bound | `.txt` moved | `.docx` moved | `d1` residual |
|---|---:|---:|---:|
| 0.5 em | 7 | 7 | 11 |
| 1.0 em | 7 | 7 | 2 |
| **1.5 em (shipped)** | **7** | **7** | **2** |
| 2.0 em | 7 | 7 | 2 |

`601_fillable_admission_form` — moved by `markcut` but outside the subset — moves at every one of
these bounds, and no other document in the corpus responds to the bound at all.

**The bound is not a blast-radius dial.** Every value from 1.0 to 2.0 em moves the *same* 7
documents and leaves the *same* residual; 0.5 em loses nine fixes and saves nothing — the footprint
is set by *which documents the guard fires on at all*, not by how far it reaches. So the honest
reading of the 1.5 em bound is: it is a safety bound that stops a 486 pt column jump from being
glued (as the 04 Dec report says), not a narrowing device. Narrowing the *distance* buys nothing;
narrowing the *writer* buys everything.

## 4. The `TxtWriter`-only version (Q3)

### Is the information there?

For this defect, yes, and it is better information than the engine has. The engine asks *geometry*:
"is the gap under 1.5 em and does the previous glyph advance?" The `.txt` carries the answer
directly — a space followed by a combining mark is not a boundary, by Unicode, whatever the gap was:

```java
// TxtWriter.java, before the control-byte clean:
String clean = weldMarks(sb.toString()) ...
```

`weldMarks` deletes a run of spaces whose next code point is `Mn`/`Mc`/`Me`, unless the run is
line-leading (so a line that begins with a mark keeps its column). It cannot touch the `.docx`:
`DocxWriter` reads `Para.runs` and `Box`, and **reads `Para.lines` zero times** (`grep -c '\.lines\b'
DocxWriter.java` → 0); `TxtWriter.write` is the only caller of this class. The change is one file,
+74/−1, `git apply --check` clean, gate-able with `-Dp2w.weldtxt=false`.

### Measured, 244 documents

| | |
|---|---:|
| `.txt` moved | **3** — `script-tamil-01`, `script-malayalam-06`, `Prakashan_Print_Fidelity_Handbook` |
| `.docx` moved (content hash) | **0 / 244** |
| `d1` | **25 → 0** |
| non-space characters changed, any document | **0** |
| lines added or removed, any document | **0** |
| spaces removed | 17 + 6 + 2 = **25**, and nothing else |
| `d1` increased on any document | **no** |

That is the whole diff of the `.txt` corpus: 25 spaces, on the 3 documents that had 25 bad spaces.
Every other byte of every other `.txt` is unchanged, and every `.docx` is unchanged.

`verify_txt.py` on the three, baseline → `TxtWriter`-only:

| document | failed checks | t01_word_accuracy | t07_symbol_counts | t12_word_invention |
|---|---|---|---|---|
| script-tamil-01 | same 2 | 60.5 → **62.0** | 756 → 756 | 0 → 0 |
| script-malayalam-06 | same 2 | 65.5 → **70.0** | 808 → 808 | 0 → 0 |
| Prakashan_Print_Fidelity_Handbook | same 4 | 98.5 → 98.5 | 1120 → 1120 | 88 → 88 |

No verdict moves, nothing regresses, and the two documents that can move on `t01` move the same
amount as they do under the `mark` guard alone (+1.5, +4.5).

## 5. The trade-off, in numbers (Q4)

**244 documents.** "Collateral" = a `.txt` that moved without fixing a `d1`, split by what actually
changed. No variant adds or removes a non-space *character* anywhere in the corpus, so the damage
column below is about word boundaries and line structure, not about letters.

| variant | docs `.txt` moved | docs `.docx` moved | docs fixed | collateral `.txt` | collateral docs that WELD two words | collateral docs whose line structure moves |
|---|---:|---:|---:|---:|---:|---:|
| `notext` | 10 | 11 | 1 | 9 | **6** | 0 |
| `mark` | 2 | 2 | 0 | 2 | 0 | 0 |
| `markcut` | 8 | 8 | 0 | 8 | 0 | 4 |
| **shipped patch** | **17** | **18** | **3** | **14** | **6** | 3 |
| **`TxtWriter` only** | **3** | **0** | **3** | **0** | **0** | **0** |

"Welds two words" = the whitespace-token count of the document fell on a document that is not one of
the fixed ones. That is the classification the `.txt` cares about: a character-multiset test calls
`mass energy` → `massenergy` a "spacing change", and it is not one — it is two words becoming one.

| variant | document | tokens |
|---|---|---:|
| `notext` | eq-display-02 | 178 → 177 |
| `notext` | eq-inline-01 | 241 → 239 |
| `notext` | eq-integral-04 | 163 → 162 |
| `notext` | 391_survey_questionnaire_grid | 82 → 80 |
| `notext` | 392_statistical_console_output | 136 → 135 |
| `notext` | Prakashan_Print_Fidelity_Handbook | 4055 → 4033 |
| **`TxtWriter` only** | script-tamil-01 | 146 → **129** (−17 = its 17 `d1`) |
| **`TxtWriter` only** | script-malayalam-06 | 101 → **95** (−6 = its 6 `d1`) |
| **`TxtWriter` only** | Prakashan_Print_Fidelity_Handbook | 4055 → **4053** (−2 = its 2 `d1`) |

The last three lines are the whole of the `TxtWriter` guard's effect on the corpus: **every token it
removes is a `d1` defect, and it removes no token that is not one.** No other document in the 244
loses or gains a token.

**The one thing the engine patch buys that the `TxtWriter` cannot**, stated as a number:
`script-tamil-01` `t01_word_accuracy` **73.6** under the shipped patch vs **62.0** under the
`TxtWriter` guard (baseline 60.5). That +11.6 is the 25 line breaks — `t01` counts a word split
across two lines as a lost word, and only the engine can put the word back on one line. It costs
18 `.docx` (and 14 collateral `.txt`) to deliver it, on top of the 3 `.docx`-free fixes.

So the ordering, if a slot has to choose: the `TxtWriter` guard is the part of this patch that is
free, complete on its own defect, and provable; the line-split is a separate fix that reaches both
writers and should be priced with the `.docx` side's verdict — which is exactly what the other agent
is measuring.

### The 136 does not reproduce

The brief says the shipped patch moves 136 of 244 `.docx`. **Measured here: 18.** Same 244 PDFs,
same patch (`git apply --check` clean, engine rebuilt before converting — `build-engine.sh` reports
the compile), before and after compared by zip-entry content hash, and the per-guard union is
exactly additive (11 + 2 + 8 with the one overlap counted once = 18), so the 18 is not an artefact
of a missing guard. I cannot reconcile 136 with any measurement I can take, and I am not going to
guess which of us is wrong; what I can say is what would produce a number in that range:

* a corpus converted by a **stale binary** and stamped with the new engine — the failure mode
  `corpus-convert.py` documents in `engine_classes_stale()`, where 244 `.docx` were certified as a
  patch's output while having been produced 27 minutes before it was applied;
* a comparison against a corpus built at an **earlier engine commit**, in which case the drift of
  every intervening patch is charged to this one;
* raw `.docx` bytes rather than content, which on this pod marks every document moved on every run
  (measured: 9/9 on an unchanged binary).

The number I can defend is 18, and the `.txt` side of it (17) is the same 17 in both readings.

## 6. Reproducing

```bash
bash tools/p2w-bench/corpus-fetch.sh
bash tools/p2w-bench/jdk-fetch.sh
export JAVA_HOME=/scratch/work/.p2w-jdk/jdk PATH=$JAVA_HOME/bin:$PATH
bash tools/p2w-bench/build-engine.sh
cd tools/engine-verify
# baseline (all guards off, including the new one)
java -Xmx900m -Dp2w.notext=false -Dp2w.mark=false -Dp2w.markcut=false -Dp2w.weldtxt=false \
     -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
     ConvertAll /path/to/pdfs /tmp/base
# TxtWriter-only
java -Xmx900m -Dp2w.notext=false -Dp2w.mark=false -Dp2w.markcut=false \
     -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
     ConvertAll /path/to/pdfs /tmp/txtonly
```

Compare `.docx` by `docx-content-changed.py`'s `content_hash`, never by raw bytes. `d1`:

```python
import unicodedata
def ismark(c): return unicodedata.category(c) in ("Mn", "Mc", "Me")
def d1(s):                       # spaces written inside a cluster
    return sum(1 for i, c in enumerate(s)
               if c == " " and i + 1 < len(s) and ismark(s[i + 1])
               and i > 0 and s[i - 1] not in (" ", "\n", "\f"))
```

Note the pod: 2 GB RAM, so `-Xmx900m` for one JVM and `-Xmx550m` for each of three; a full
244-document pass is 4–6 minutes at three workers.

## 7. What is not answered

* **The line-split fix was not built.** A `TxtWriter` join is *possible in principle* — the class
  already holds `lineX`/`lineY`/`lineSize` — and the 04 Dec fixer slot established that the split is
  **downstream of `toLines`** (`tools/p2w-bench/FINDINGS/TXT-INDIC-CLUSTER-SPLIT-IS-A-TXTLINE-NOT-A-
  TOLINES-CUT-04DEC-fixer.md`), i.e. it is a model line or a `TxtWriter` column split, not a segment
  cut. Whether the two fragments are one `Para` with two `lineY` entries or two `Para`s is the one
  probe that names the file, and it was not run here. Until it is, the line-split belongs to the
  engine and its `.docx` cost belongs to the other agent's measurement.
* **`t01`/`t07` are not clean instruments for these documents.** Against PyMuPDF they charge the
  reference's `/ActualText` residue as lost text: `script-devanagari-heavy-08` and
  `script-kannada-05` fail `t01` at 82.2 and 75.2 with `d1 = 0` and no `.txt` fault at all. Every
  `t01` number in this report should be read as "improved against a reference that is itself wrong",
  and the `d1` column as the reference-free measure.
* **The bound was swept on the 25 documents that any guard moves, not on all 244** — the 18-document
  subset plus the 7 further documents the full-corpus runs showed a guard moving
  (`391_survey_questionnaire_grid`, `392_statistical_console_output`, `601_fillable_admission_form`,
  `balance-sheet-and-profit-loss`, `balance-sheet-two-columns-of-figures`, `eq-fraction-03`,
  `406_passport_mrz_page`). The seven behave identically at 0.5, 1.0 and 2.0 em — only
  `601_fillable_admission_form` moves, and it moves at every bound, because the `prevAdvances` half of
  the `toLines` guard is not bounded at all. A document outside these 25 cannot respond to the bound,
  because no bound moves it.
