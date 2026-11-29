# The ten unmeasurable documents render in 7–9 seconds. The failure is the renderer's launch, not the paper.

**29 Nov 2026 · relay fixer slot 19:22 IST · measured after the report was committed · nothing committed to the engine**

The 20:31 report named ten documents that `soffice` refuses and that `p2w.py` therefore retires
permanently in `PRE/.soffice-fail`, which is what stops `rank.py` from publishing and the third leg of
the gate from ever being earned. This is the first measurement of whether those ten documents are
actually hard to render.

**They are not.**

| test | result |
|:--|:--|
| `soffice --headless -env:UserInstallation=file:///tmp/probe/lo-<doc> --convert-to pdf` on `very-long-single-column-table` | **7 s**, 60 348-byte PDF |
| same on `bank-statement-5-pages` | **8 s**, 70 881-byte PDF |
| same on `416_many_tiny_pages` (300 pages, the EXEMPT one) | **7 s**, 267 071-byte PDF |
| one launch, six of the ten at once, fresh profile | **9 s**, **6 of 6** PDFs written |

So a 90 s ceiling is not what stops them, and neither is their size: the batch of six does in nine
seconds what nine `p2w.py` calls could not do in 90 s each.

## What did reproduce, and it is worth the next run's first probe

Two launches **sharing one profile directory**, started together:

```
launch A: very-long-single-column-table.docx  -> NO PDF
launch B: bank-statement-5-pages.docx         -> PDF, 70 881 bytes
```

One of the two was silently dropped, in 9 s, with no error - which is the exact shape of the log line
this run could not explain:

```
[14:29:00] soffice gave no render in 0s for: 381_incident_report_timeline.docx, 382_architecture_diagram.docx,
           383_api_docs_page.docx, 38_faux_bold_italic_synthesised.docx, ... (12 names)
```

**A launch that returns in 0 s and writes nothing is a launch that never ran**, not a document that
timed out: 0 s is a lock, a refused `-env:UserInstallation`, or an executable that was not there. The
12 documents charged in that line include ones that are in nobody's unrenderable list.

`p2w.py:348 _soffice_profile()` already gives each **process** a profile of its own
(`p<pid>-<uuid>`) and `fresh=True` exists for exactly this case, and `_soffice_warm()` is keyed by
profile. So the poisoned-profile story does not fit the per-process design on its face, and this run
did not find what does fit. Two candidates, both cheap to test and neither tested:

1. **`_soffice_warm(prof)` is the orphan.** It launches once per profile with a 45 s timeout and is
   killed by process group; if it is the launch that fails, every later conversion on that profile is
   charged a failure and the profile is never replaced (`fresh=True` is only passed on a retry path).
2. **The retry's own deadline.** `soffice_pdf([f], PRE, deadline=min(end, t_one+PER_DOC))` - when
   `end` has already passed, the guard at `SOFFICE_MIN_LAUNCH_S` is meant to catch it, and the log shows
   it did not fire for these ten.

## The test that would settle it, and the prediction

Run the ten through `p2w.prerender()` itself, with `_soffice_profile(fresh=True)` forced before each
launch, and count PDFs in `PRE/`. **Prediction: 10 of 10 appear, none of them in more than 15 s**,
because the same bytes render in 7-9 s by hand. If that holds, the defect is the launch path and the
retire rule, and the fix is to make a 0 s no-render launch count as a renderer failure - never as a
document failure - so that no document is retired by it.

`PRE/.soffice-fail` should then be cleared for those ten by id, not by pattern, and one `p2w.py
--budget 250` call should score them, which is all `rank.py` needs to publish and the gate to stamp.
