# The floored box declared `exact` closes 4 LibreOffice refusals and 1 Google refusal — and the Google leg is what a slot cannot buy

**14 Dec 2026 · relay slot (claim 09:01Z) · STAGE A · engine in tree `ee5a5b45773ee07f` (reverted, nothing landed)**

## What was read live, at 08:47Z, before anything was changed

| | |
|---|---:|
| Google refused (page count) | **15** of 244 |
| LibreOffice refused (page count) | **6** of 244 |
| Documents clean in Google | **13** of 244 |
| Documents clean in LibreOffice | **66** of 229 pairs |
| Pending rows | **233** (`pending.py`, full-history clone; 17 blocked on a Google measurement) |

Stage A, so the only row this run could take was `[page-count]`.

## The arm, and where it came from

`FINDINGS/11DEC-THE-FLOORED-AUTO-BOX-IS-WRITTEN-IN-THE-WRONG-UNIT-3-LO-REFUSALS-MEASURED-NOT-LANDED-relay.md`
measured this on 11 Dec and reverted it for blast radius. It was not in the brief's list of arms to
build next, and it is the highest-value unlanded arm in the repository: three LibreOffice refusals
close on documents Google does not refuse.

`DocxWriter.spacing()`'s auto branch floors a paragraph whose pitch is under one box:

```java
int lineOut = 240;
if (b < 0) { lineOut = (int) Math.max(1L, (long) beforeTw + lineTw); b = 0; }
return "... w:line=\"" + lineOut + "\" w:lineRule=\"auto\"/>";
```

`lineOut` is **twips**; `w:lineRule="auto"` reads `w:line` as **240ths of a line**. So the advance the
engine solved for (13 twips on `script-tamil-01`) was declared as 13/240 of a line, and no reader
lays a paragraph shorter than its own glyphs: the floor did nothing. The arm declares the floored
box `exact`, where the same number is twips again, and leaves the non-floored box at `auto` (one
reader line, which is what that branch means):

```java
boolean floored = false;
if (b < 0) { lineOut = ...; b = 0; floored = true; autoFloorHits++; }
return "... w:line=\"" + lineOut + "\" w:lineRule=\"" + (floored ? "exact" : "auto") + "\"/>";
```

## Measured

Built clean (`build-engine.sh`, 7 s), corpus converted on the arm engine `3207f5861e337b23`
(`corpus-slice.py --budget 240 -j 6`: 140 converted, 0 failed, 193 s, DONE 244 of 244).

**Blast radius: 77 of 244 `word/document.xml` change** (11 Dec measured 99 on a different engine).

### LibreOffice leg — the six refused documents, before and after

`gverify.collect_lo(name, force=True)`, arm against the store's HEAD row:

| document | HEAD pages | arm | arm checks |
|---|---:|---|---|
| `78_mixed_english_devanagari_line` | **2 refused** | page count matches | 38/42 |
| `legal-indian-court-03` | **3 refused** | page count matches | **42/42 - every check passes** |
| `script-tamil-01` | **2 refused** | page count matches | 39/47 |
| `newspaper-2col-fullwidth-headline` | **2 refused** | page count matches | 41/42 (only `18_displacement`) |
| `041122-Account_Opening_Form` | 10 refused | 10, still refused | 25/47 |
| `Account_Opening_Form_Fillable_filled` | 10 refused | 10, still refused | 24/47 |

**LibreOffice refusals 6 → 2** on the decisive set, and `legal-indian-court-03` becomes a document
that passes every LibreOffice check offered.

### Google leg — 6 of the 15 refused documents, through Drive, unique names, copies deleted

`gpage.py --tag p2w-floor-exact-14dec --suffix floorx15 --jobs 5`:

| document | source | HEAD | arm | |
|---|---:|---:|---:|---|
| `newspaper-2col-fullwidth-headline` | 1 | 2 | **1** | **CLEARED** |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 19 | **13** | improved, still refused |
| `300_prescription_rx` | 1 | 2 | 2 | unchanged |
| `bus-timetable-station-left-times-right` | 1 | 2 | 2 | unchanged |
| `price-list-2col-dense-right-aligned` | 1 | 2 | 2 | unchanged |
| `price-list-right-aligned-amounts` | 1 | 2 | 2 | unchanged |

Nothing got worse in Google on the six measured. Nine of the fifteen and 62 of the 77 changed
documents were not reached.

## Why it was not landed

`regress.py --check` refuses the commit, correctly: the engine changed, so both legs are blind, and
an engine change with a 77-document radius measured on 4 LibreOffice rows and 6 Google rows is a
sample. The tree is back at HEAD, the LibreOffice store rows taken on the arm engine are reverted
with it (a verdict stamped for an engine the tree does not contain is the defect `OWNERSHIP.md` 4b
exists to prevent), and no engine change is in the tree.

## The finding that outlives the arm: the Google leg costs ~50 s a document

Six documents in one 300 s call at `--jobs 5`, i.e. the concurrency bought almost nothing and each
document cost about 50 s across four Drive calls (upload-from-URL, copy-to-Google-Doc, export, two
deletes). A 77-document leg is therefore **~64 minutes**, and the 244-document leg that `OWNERSHIP.md`
4b demands before any engine change is **~3.4 hours** — longer than any slot this pipeline has ever
had. That is the mechanical reason six consecutive runs have ended with "measured, not landed", and
it is a pipeline defect, not a corpus one:

1. The upload source is a GitHub release asset and Drive fetches it server-side; measure whether the
   latency is in that fetch, in the convert, or in the export, and drop the step that dominates.
2. A page count does not need an export: `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` to PDF is the
   expensive tail. Google's own document metadata carries a page count for a Google Doc that has been
   converted, and if that number agrees with the exported PDF on ten documents it is a valid cheaper
   instrument for the refusal count specifically.
3. Whatever the answer, it must be measured before the next engine change is attempted, because the
   current cost is what makes every arm unlandable.

## What the next run should do with this

Land this arm, and it needs only the measurement it does not have: the full-corpus LibreOffice leg
(`gverify.py --lo-stale`, local, no Drive) and the Google page count on the 77 changed documents. The
four LibreOffice refusals and the one Google refusal are already measured and reproduce on a clean
build. Nothing about the arm needs rediscovering.
