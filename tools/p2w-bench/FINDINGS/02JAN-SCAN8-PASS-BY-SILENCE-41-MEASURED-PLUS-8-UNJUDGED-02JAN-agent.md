# The 8 scan/hand-note documents pass 41/41 by silence - the clean count is 41 measured + 8 unjudged (sub-agent 02 Jan)

Sub-agent `scan8-pass-by-silence`, 02 Jan 2027, read-only on the repo.

**Verdict: the 8 image-only scan/hand-note documents are not clean on evidence - 33 of the 41
checks offered to them have no subject on an image-only source, and the 18_displacement page loop
iterates over the source's pages-with-runs, which is empty.**

# Are the 8 image-only "scan"/"hand-note" documents a genuine 41/41 clean in Google?

**Verdict: NO — they pass by silence.** They are clean only because 33 of the 41 checks offered to them
have no subject on an image-only source, and the one check that used to convict a scanned page
(`15_stamp_on_scanned_page`) was fixed in the direction that makes a text-less page unfailable.
Nothing was touched in the repo; every number below was measured in this sandbox against HEAD.

## 1. What decides 41 rather than 42/47

`checks["45_char_accuracy"]` is **not added at all** when the source has no characters
(`verify_google.py:4591`):

```python
    # A DOCUMENT WITH NO SOURCE TEXT CANNOT BE JUDGED ON CHARACTER ACCURACY - ABSTAIN.
    if not s_cs:
        pass
    else:
```

`compare()` scores `"total": len(checks)` (`verify_google.py:7118-7120`) — "A check that had nothing to
judge is simply absent from `checks`, so it does not enter `total` - that is what abstention means and
why the denominator moves" (`verify_google.py:7096-7098`). So 42 (a text document, no tables) minus
45_char_accuracy = **41**; the five table checks `62-66` abstain on these documents as well (no tables),
which is why table documents read 47. Reproduced by running `compare()` on a synthetic one-page
image-only pair: total **41**, absent `45_char_accuracy` + `62/63/64/65/66`.

## 2. 18_displacement is *evaluated* but has an empty population

The key is written — `18_displacement -> (source=0, render=0, ok=True)` — but the page loop iterates over
the **source's** pages-with-runs (`verify_google.py:6525`), which is empty:

```python
    for pg in sorted(set(r["page"] for r in s_runs)):
        flat_src = [r for r in s_runs
                    if r["page"] == pg and (r["page"], r["ry"], r["text"]) in flat]
        ...
        if not flat_src:
            continue
        # Upright text on the page and none of it matched: the render lost the page. That is
        # still a failure here - 15_stamp_on_scanned_page was passed by a render with no text
        # layer at all when this scored 0 of 0.
        if not ds:
            bad_pages.append(pg)
            continue
```

`bad_pages` stays `[]`, and `checks["18_displacement"] = (0, len(bad_pages), not bad_pages, ...)`
(line 6592) is therefore `True` on **0 judged runs**. Note the nuance the brief asks about: the
`if not flat_src: continue` guard is *not* the branch that does the work here — it is for a page whose
lines are all rotated. On these 8 the outer `for` never iterates at all. The stored detail matches
exactly: `runs_matched: 0, pages: [], n_out: 0, bad_pages: []` on all 8.

The same vacuity holds for the rest of the text family, by their own predicates:
`17_matched_runs` → `matched >= -(-len(s_runs)*9//10)` = `0 >= 0` (line 6442);
`04_chars_missing` / `05_chars_extra` → both multisets empty, `not chars_missing`, `extra_n == 0`;
`34a/34b/34c` and `43_within_10pt_x` → the `none or ...` / `(not pairs) or ...` clause;
`37_super_subscript` → `c["37_super_subscript"] = (s_sc, 0, True)` with `s_sc == 0`;
`14_filled_shapes` → "Source has no filled ink: there is no area to fall below ... A render that GAINS
fills is not a loss and passes" (line 6136-6140); `59_shape_anchor`, `26/27/28`, `31`, `32`, `35`, `36`,
`38`, `40`, `44`, `46`, `47`, `50`, `51`, `52`, `53`, `60`, `61`, `10`, `13`, `23`, `25` — all read
`source=0, render=0`.

## 3. This class of defect is already named in the repo

`tools/p2w-bench/FINDINGS/01JAN-18_dA-shapeanchor-01-59_SHAPE_ANCHOR_PASSES_BY_SILENCE_ON_AN_UNJUDGED_PAGE-01JAN-agent.md`
documents exactly this shape for `59_shape_anchor`: "the verdict at line 2765 reads
`not anchor_bad_pages == True` on **0 judged runs**". It is the same artefact here, one level up:
the whole document is unjudged, not just one check.

## 4. What the 41/41 actually rests on

Of the 41 checks offered, **33 pass with nothing to judge** (source=0 and no matched pair); only **8**
have a subject: `01_page_count` (1 vs 1), `08_image_count` (1 vs 1), `39_image_position` (image within
4 pt), `48_image_area` (468180 vs 468180 pt², floor 90 %), `49_page_size`, `54_image_dpi` (docx dpi ≥
60 % of source dpi), `55_orientation_mix`, and `42_justification_edges` (render-side only, source 0).

That evidence says: *a picture at least as large as the source's is in roughly the source's place, at
adequate resolution*. It does **not** say the pixels match. The verifier has **no source-page-vs-render
raster comparison** — `_page_array` is used only to read a background colour behind text
(`_visual_counts`, line 909-955), and the checks that would judge a scan's content (`04`, `05`, `17`,
`18`, `45`) are all keyed to source text runs that do not exist.

## 5. The numbers

| quantity | value |
|---|---|
| corpus / clean in `benchmarks/gverify` | 244 / 49 |
| clean documents offered **42** checks, `runs_matched > 0` | **41** |
| clean documents offered **41** checks, `runs_matched == 0` | **8** (exactly the scan/hand-note set) |
| documents in the whole corpus with `runs_matched == 0` | 9 — the 8 plus `15_stamp_on_scanned_page` (source *has* text, render lost it: fails 8 checks, 34/42) |
| checks offered to the 8 | 41 (45_char_accuracy abstains; 62-66 abstain) |
| of those, passing with source=0 / no matched pair | **33** |
| of those, resting on real evidence about the image | **7** (+1 render-only) |

So "clean" is **not the same claim** for these 8 as for the other 41. For a text document, clean means
every character present, every run matched, displacement within tolerance, char accuracy ≥ 97 %, etc.
For these 8 it means *no offered check had a subject*. 49 = **41 genuinely measured clean + 8 unjudged**;
the pipeline's "243 of 244 pass every check offered" is really 235 measured + these 8, and the 8 should
not be spent as evidence that anything about the scan conversion is faithful.

One further fact a fixer must weigh: `FINDINGS/17DEC-THE-EIGHT-SCANS-NOW-CARRY-THEIR-OCR-AND-THE-TWO-INSTRUMENTS-DISAGREE-17DEC-fixer.md`
records that the pipeline's own conversion path (`corpus-convert.py` + `ocr-sidecar.py`) produces a
517-718-character .docx for these documents, and the same 41-check table then scores them **38 of 41**
(failing `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge`) — "the render carries text the
source PDF does not". The committed `.docx` under `tools/engine-verify/--help/` for these 8 is a single
page-anchored picture with **0 characters**, which is the empty build that produces 41/41. The clean
is therefore an artefact of which build was measured, not of the scans being faithfully reproduced.

## Recommendation (one sentence)

Stop counting these 8 as clean: report them as a separate **unjudged** class (49 = 41 measured + 8
unjudged) and, before they can re-enter the numerator, add the one check they lack — a source-page vs
Google-render raster comparison with a stated pixel tolerance — so a fixer run is judging the scan
rather than the absence of a text layer.
