# 18_displacement: the row-pitch patch has a guard, and the guard is the whole problem

**30 Nov, fixer slot 05:51. Three guard variants of `ROW-BORDER-PAIR-30NOV.patch`, each built and
measured in Google Docs. One document becomes CLEAN. One document breaks. The break is not the
type-size guard, and it is not the row's line count either.**

## What the patch does

Google lays a ruled table row at its declared `w:trHeight` **plus the row's own horizontal border
pair**, so a `sz=3` table (pair 15 twips) is drawn 0.75 pt taller a row than it was declared. The
patch subtracts the pair from the declaration, on Google's 15-twip rung, where `pitchBinds`.

## The three guards, measured

| guard | `303_discharge_summary` | `314_tender_rfp_boq` | verdict |
|:--|:--|:--|:--|
| **A** type only: `declTw - pair >= typeOnlyTw`, clamp `rowLineTw` to the new content | **47/47 CLEAN** (was 46/47, `18` gone) | **41/47** (was 44/47: **gains `18_displacement` and `25_invisible_text`**, loses `42_justification_edges`, `63_table_rows`) | breaks a document |
| **B** seat the line: `declTw - pair >= rowLineTw`, no clamp | 46/47 (unchanged - the correction never fires) | 44/47 (unchanged) | moves nothing |
| **C** single-line rows only: `contentTwHere <= rowLineTw` + A's type test | **47/47 CLEAN** | **41/47** - the same four checks as A, plus `59_shape_anchor` 68->14 | breaks a document |

## The finding

**`314_tender_rfp_boq` passes guard C's single-line test and still breaks.** So its rows are not
multi-line rows; the 30-twip cut is not wrapping text. Guard C was written on the hypothesis that
A broke 314 by pushing overflow out of a wrapped cell, and that hypothesis is **falsified** - the
document's rows are one line each and it breaks anyway.

What A and C have in common is that they *fire* on 314; B never fires on it. So the question the
next run must answer is not "how do I scope the correction" but **"what is different about 314's
rows"** - and the candidate the evidence points at is the one guard C accidentally exposed:
314 reports `59_shape_anchor` source=68 render=14 under the patch and **does not report it at all
unpatched**. A row-height change that moves anchored shapes is a document whose rows are not the
thing setting its geometry. Read 314's `.docx` for anchored shapes inside table rows before
writing a fourth guard.

## What was not landed, and why

Not landed: **no document gets worse**, and A and C both take 314 from 44/47 to 41/47. The patch
stays in `PATCHES/`, with this file as the reason it is still there. `app/` was reverted; the
engine is at HEAD; `regress.py --check` PASSes.

## What WAS landed this run

`corpus-slice.py` now converts shards through `cc.convert_shard()` instead of one document per
`cc.convert_one()` JVM. 214 documents in **one 265 s slice** with the stamp written, against five
slices and ~888 s before. That is what makes this finding usable: the gate that refused the patch
last run now passes in one call, so the next run can land a variant the moment one survives.
