# The cell-box patch moves 67 of 214 documents, not "a handful" — and the changed-only score path cannot engage on a fresh pod

**02 Dec 2026, fixer slot 18:56.** HEAD `630a4c2d` / engine `2d7332b40254490c`; patched engine `ffff788a45e8e14f`.
Patch: `patches/18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch`.

## Why this was measured

`FINDINGS/18-displacement-CELLBOX-PATCH-GATE-VERIFIED-ON-TODAYS-TREE-02DEC-relay.md` (14:29) left this
patch one step from landing, and `FINDINGS/18-DISPLACEMENT-SINGLE-LINE-CELL-BOX-FOOT-02DEC-relay.md`
(00:14) measured it in Google on **one** document (41/42 -> 42/42) and in LibreOffice on **six**
(3 FAIL -> PASS, 0 PASS -> FAIL). Its own §"The yield is narrower than the class size" said the patch
fires only where `rowParts <= 1 && cellBoxTw * 2 < rowTwHere` and counted `w:spacing` pairs on a sample
of seven documents: 30 half-row boxes on one, 1 on two, 0 on four.

**A patch whose blast radius is unknown is not landable, whatever its proof.** So before spending the
slot on a 49-minute score pass, I measured how many documents the patch actually rewrites.

## The measurement, and how to repeat it

`word/document.xml` is byte-identical across conversions of the same PDF on the same engine
(`FINDINGS/writer-determinism-ZIP-MTIME-ONLY-26NOV-relay.md`: only the ZIP entry mtime differs). So a
sha256 of `word/document.xml` isolates what a patch changed, and nothing else.

```
1. apply patch, build-engine.sh, corpus-convert.py --ensure -j 4   -> 214/214 on ffff788a
2. sha256(word/document.xml) of all 214 .docx                      -> patched hashes
3. git checkout -- app/, build-engine.sh, corpus-convert.py --ensure -j 4  -> 214/214 on 2d7332b4
4. sha256(word/document.xml) of all 214 .docx                      -> baseline hashes
5. compare
```

| | count |
|:--|--:|
| documents whose `word/document.xml` the patch changes | **67** of 214 |
| documents it leaves untouched | 147 |
| of the 67, documents that now carry a `w:spacing ... w:line=` | 67 |
| documents the carried finding sampled | 7 |

Both directions were converted to completion (214/214, `-j 4`, 1.2-2.0 min each) before hashing. A
first attempt compared a partially converted corpus and reported 62 text differences; that number was
an artefact of the partial conversion and is discarded. **A conversion killed by the 290 s call limit
leaves a mixed-engine corpus, and any hash comparison run against it is meaningless.**

## What this falsifies

The carried finding's own conclusion - *"on this sample it is a handful"* - is falsified at the byte
level. The condition it quotes is a condition on **one** spacing site; the patch reaches 67 documents,
which is 31% of the corpus, on a proof of **one** document in Google and six in LibreOffice.

The seven sampled documents were not a random seven: `74_balance_sheet_indented_subitems` is the
document the patch was built for. Counting spacing pairs on the documents you already know fire is a
census of the positive, not of the class.

## Why it still cannot be landed this slot, and this is the pipeline's actual blocker

`p2w.py` scores LibreOffice renders against the PDF and stores one result per document in
`/scratch/work/p2w/dist2`. **That directory is on the pod, and the pod does not survive the run.**
Nothing seeds it; `benchmarks/` carries no copy (0 DIST files in the tree). Measured this slot:

| step | result |
|:--|:--|
| `p2w.py --status` on a fresh pod | `measured 0/213 remaining 213` |
| one 290 s slice (`--budget 120`) | 21 documents, i.e. **13.8 s/document** |
| therefore a full 213-document pass | **~49 min**, not the 43 in the brief |
| `corpus-changed.py --record` after patching | **REFUSED** - 129 documents "listed as changed and have no verdict on engine ffff788a" |
| `corpus-changed.py --status` | manifest recorded **2026-11-29T04:25:21**, 129 of 214 changed |
| `rank.py` | refuses a table that holds fewer scores than the corpus expects |

The circle: the manifest only rotates after the changed documents have a verdict, and they only have a
verdict after a full pass, which the manifest exists to avoid. On a fresh pod no document has a
verdict, so `--record` **can never** rotate, so `score-slice.py` **always** does the full pass. The
`P2W_CHANGED_ONLY` path the brief describes as "about thirty seconds" is unreachable in the one
situation every run is actually in.

That is the mechanical reason 218 attempts produced 0 kept changes, and it is not a shortage of good
patches. A 90-minute slot that must spend 49 of its minutes on a proxy renderer has one attempt in it,
and one attempt is what every previous run spent.

## What the next run should do, in this order

1. **Seed the store.** After one full `score-slice.py --until-done`, copy `dist2/` into the repo
   (`benchmarks/DIST/`, 213 small JSONs) and have `pod-prep.sh` restore it on a fresh pod. Then a patch
   costs convert + score-the-changed-docs + rank, which is minutes. This is worth one whole slot and it
   pays back on every slot after it. It is the only change that turns 49 minutes into 30 seconds.
2. **Do not land the cell-box patch on the 02:14 proof.** It needs a Google sample of the 67, not of
   the 7 the finding chose. The documents it moves include `36_embedded_subset_font`,
   `38_faux_bold_italic_synthesised`, `16_right_aligned_amounts_txtpos`, `41_coloured_headings_white_bg`
   and `401_trifold_brochure` - none of them a half-row box, all of them now carrying a `w:spacing`
   `w:line`, and none of them in the six LibreOffice documents the patch was measured on.

## What would prove this wrong

- A run that reproduces the 67 with a different method: `corpus-convert.py` twice on the same engine
  must give 0 changed `word/document.xml`, and the patch must then give 67.
- A Google render of a document outside the carried finding's seven where the patch fires and the check
  it moves is already passing at HEAD.
