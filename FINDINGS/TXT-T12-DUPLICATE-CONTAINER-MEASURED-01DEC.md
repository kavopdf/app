# t12: the same drawn run is written twice, once as a paragraph line and once as a table cell

**Measured 01 Dec 2026, fixer relay slot 05:11. Engine `a05b20eb05fe0fc8` + `patches/TXT-DUPLICATE-CONTAINER-01DEC.patch`
(TxtWriter.java only). Instrument: `verify_txt.py`, the same one that produced `txt/RANKING-TXT.csv`.**

## The construct

`TxtWriter.java` holds no characters of its own; it emits model text plus whitespace. Its only duplicate
suppression is the `LastLine` paragraph dedupe at `TxtWriter.java:565-568` - *consecutive* paragraph lines,
exact to 0.01 pt. `appendTable` is never handed it, so when the model puts the same drawn glyph run into a
table cell **and** a paragraph line on one baseline, the writer emits both copies in full. `t12_word_invention`
counts the surplus characters, because a multiset difference cannot tell an invented character from a
duplicated one.

## Before and after, on the document that carries it

| document | t12 surplus, before | after the patch | result |
|:--|--:|--:|:--|
| `600_reviewed_invoice_with_annotations` | **83** | **30** | still FAIL - 53 characters of a duplicated run removed, 30 remain |

The 53 are the FreeText annotation: its `/AP` draws it into the page text, and its `/Contents` is hoisted and
written a second time. The **remaining 30 are a policy question, not a bug**: a sticky note's `/Contents` is
not drawn anywhere on the page, so the glyph walk does not carry it and the `.txt` that prints it invents
every one of those characters. Resolving it needs a decision - is a sticky note page text or a comment? - and
`50_annotation_text` requires that string to stay in the **.docx**, which is a different writer. It is not in
this patch.

## Blast radius, measured on four documents, not the corpus

| document | before | after | verdict |
|:--|--:|--:|:--|
| `68_journal_wide_table_spanning` | PASS | PASS | no change |
| `76_devanagari_table` | PASS | PASS | no change |
| `041122-Account_Opening_Form` | t12 14 | t12 14 | no change |
| `Prakashan_Print_Fidelity_Handbook` | t12 88 | t12 88 | no change |
| `600_reviewed_invoice_with_annotations` | t12 83 | t12 30 | improved |

**Not measured: the other 209 documents.** This is a lead, not a kept attempt, and the reason is time: the
patch is `TxtWriter.java`-only, so it cannot move a `.docx` byte (`regress.py:102` excludes only
`TxtWriter.java` from the docx fingerprint) and the docx table stays valid - but the gate still requires
`txt/RANKING-TXT.csv` to be measured on the new engine, and a full re-convert (214) plus `restamp_txt.py` did
not fit the slot that remained after the pod was prepared.

## What the next run should do

1. `git apply patches/TXT-DUPLICATE-CONTAINER-01DEC.patch`, `bash tools/p2w-bench/pod-prep.sh` (it recompiles),
   then force a re-convert (`corpus-convert.py --force`; `p2w.py` reports DONE without it because the docx
   fingerprint does not move when only `TxtWriter.java` changes).
2. `restamp_txt.py --run` until complete, `--report`, `--apply`, then `regress.py --check`.
3. If it holds, commit. It buys **one** document (`600`) at most, and only if the sticky-note policy is settled
   the same run - so weigh it against the docx prize before spending the slot.
