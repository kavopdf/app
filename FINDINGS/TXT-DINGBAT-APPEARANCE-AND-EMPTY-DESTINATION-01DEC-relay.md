# .txt instrument: the symbol appearance (landed) and the empty destination (refuted)

**01 Dec 2026 · slot 23:24 IST · engine `acb7dd9` · corpus 214 PDFs, all 214 re-scored**

Two instrument questions, both taken from
`FINDINGS/29NOV-TXT-FIVE-FAILURES-ROOT-CAUSE.md` (its P6 and P8). One is landed and one is refuted.
Every number below came from `verify_txt.py` run on the real corpus output in `/scratch/work/p2w/out`,
before and after, on the same tree.

---

## 1. P6 — a symbol appearance contributes no character. LANDED. +1 clean document.

**What the repo said.** P6 is written as "a span whose face is ZapfDingbats contributes no character"
in `glyph_truth`. Implemented exactly that way it changed **nothing**: `601_fillable_admission_form`
still scored 6/7 with `t01` 97.6.

**Why.** The two ticks are not page content. The page's `/Resources /Font` holds only `/hebo` and
`/helv`; the ZapfDingbats face (object 50) is reached only from a checkbox widget's appearance — the
widget's `/AP /N` is a **sub-dictionary** (`/Off 56 0 R /Yes 57 0 R`), and the stream that finally
draws the tick is a 9x9 Form invoked by it. `get_text()` paints every annotation appearance into the
page text, so the source carried two `3` characters that the glyph walk never saw, and the existing
`_ap_stream_text` returned `""` for every checkbox in the corpus because it looks for `/N N 0 R` and
not for the keyed form.

**What was changed** (`tools/p2w-bench/verify_txt.py`):

* `_ap_selected_xref` — read `/AP /N` as a stream **or** as a state dictionary, selecting `/AS`;
* `_appearance_dingbat_chars` — walk that stream's own `/Font` resources and the `/XObject` it
  invokes (depth 3), and count the characters drawn through any face with no Annex D table;
* in `glyph_truth`, remove those characters from `declared_page` by count, and count the removal in
  `stats["dropped_symbol"]`.

The rule is on the **face**, not on a document: a character drawn through a face with no Annex D entry
is a character nothing can name, so the source contributes nothing for it. It also drops the 5 the
filled bank form draws, and it does not touch `Prakashan`'s `Noto-Sans-Symbols`, which is a Unicode
face, not Annex D.

**Measured.**

| | before | after |
|:--|:--|:--|
| `601_fillable_admission_form` | 6/7, `t01` 97.6 FAIL | **7/7 PASS** |
| corpus clean of 214 | 210 | **211** |
| documents worse | — | **0** |

The "0 worse" is a row-by-row comparison of `txt/RANKING-TXT.csv` at HEAD against the file written
after a full 214-document re-score — not the tool's own verdict.

## 2. P8 — an empty `/ToUnicode` destination contributes no character. REFUTED as an instrument-only change.

**What was tried.** `_empty_destination_codes` collected the bfchar sources whose destination is the
empty string (`<03cc> <>`), and `glyph_truth` deleted the characters they draw from `declared_page`
instead of replacing them with U+FFFD. Measured on the same three documents:

| document | before | after | verdict |
|:--|:--|:--|:--|
| `Prakashan` `t03` | source 421, txt 390 | source **392**, txt 390 | better — 2 short instead of 31 |
| `Prakashan` `t07` | 1171 / 1120 | **1121** / 1120 | better — 1 short instead of 51 |
| `Prakashan` `t01` | 98.5 | **93.0** | worse |
| `Prakashan` `t12` | 88 | **448** | much worse |
| `601` | PASS | PASS | unchanged |

**Why it is refuted.** The 29 Nov file says "the `.txt` (PDFBox) is right; the reference is not". It is
half right. The `.txt` does not carry the Malayalam or Urdu letter the glyph really is — it carries the
**same `chr(code)` fallback** the reference carries, because PDFBox has no better answer either. So the
two sides agree today on those 43 codes, and deleting the character from the reference side alone
converts an agreement into 360 invented characters. P8 can only be landed **paired with an engine
change that emits nothing for the same codes** — which is exactly what the 29 Nov file says about P5,
and it is the same pairing P5 needs. Reverted; `git diff` on `verify_txt.py` is empty.

**What this corrects.** P8's row in the 29 Nov table says it "completes P7 and P5" and leaves
Prakashan clean. It does not, on its own, and it makes the document worse: `t01` 98.5 → 93.0 and `t12`
88 → 448. The pair (engine emits nothing + reference emits nothing) is still unmeasured.

## 3. A third defect found on the way: the rotation cursor never advanced

`txt_rank.py` computed the cursor as `(_cur + n) % len(ds)` **after** `ds` had been replaced by the
n-document slice, so `len(ds)` was `n` and the cursor was always 0. Twelve consecutive
`--rescore` passes each printed `scoring 20 of 0` and the table still held the same four failures —
the exact starvation the cursor was added on 30 Nov to stop. Fixed: the modulus is the corpus length.
Measured: the pass after the fix reported `scoring 20 of 20` and the cursor moved.
