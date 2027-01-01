# 02 JAN — GOOGLE HONOURS `w:line` UNDER `lineRule="auto"` — MEASURED (the engine's standing belief is refuted)

**Sub-agent `wline-auto-01`, fixer run 02 Jan 2027. Read-only on the engine; nothing in the engine was changed.**

The engine's comments (DocxWriter.java, the auto branch and the widgetAuto branch) state that
Google **IGNORES** `w:line` under `w:lineRule="auto"`. A synthetic probe rendered through Google
Drive (upload -> convert -> export PDF -> PyMuPDF baselines) refutes that: Google lays
`pitch = (w:line/240) x r_face x size`, exactly and linearly, at every point of a 7-value
ladder x 2 faces x 2 sizes (ratio 1.00000). What Google ignores is `w:line` under
`lineRule="exact"` — not under auto.

Consequence for the 18_displacement class: the gap between Google's box (DejaVuSans 1.2153)
and LibreOffice's (1.1641) **cannot** be closed with `w:line`, because Google reads the same
`w:line` as LibreOffice. The LO penalty of the pitch-exact face box (attempt 124) can be
reduced (by putting the box in a smaller `w:line`) but never removed: LO truncates the
multiple to a whole percent and its base is always the smaller of the two.

---

# Does Google Docs honour `w:line` under `w:lineRule="auto"`? — measured

**Answer: YES. Google honours it, and it honours it exactly linearly.** Google lays
`pitch = (w:line / 240) × r_face × size`, where `r_face` is the same per-face box constant already
measured at `w:line=240` (DejaVu Sans → Verdana 1.21533, Arial → ArialMT 1.14990). Raising
`w:line` from 240 to 253 raises the rendered line pitch by **exactly 253/240 = +5.4167 %**:

* DejaVu Sans (→ Verdana) 11 pt: **13.3687 pt → 14.0928 pt = +0.7241 pt per line**
* Arial 11 pt: **12.6489 pt → 13.3341 pt = +0.6852 pt per line**

**The engine's standing belief — "Google is documented in the engine's own comments as IGNORING
`w:line` under `lineRule="auto"`" — is refuted by measurement.** What Google ignores is `w:line`
under `lineRule="exact"` (it re-imports `exact` as `auto` and lays the face's natural box — that is
the 13 Dec finding). Under `auto`, `w:line` is a live multiplier in Google.

**Consequence for the proposal: it is refuted.** The proposed construct (keep
`before' = pitch − r_g·size` for Google and raise `w:line` 240 → 253 so LibreOffice still advances
what it advanced at HEAD) cannot work, because Google reads the same `w:line`. On the exact two-arm
probe below, Google's per-paragraph advance goes **14.719 pt → 14.743 pt** (overshoot against a
14.0 pt source pitch grows from **+0.719 to +0.743 pt per line**), while LibreOffice's advance goes
**14.100 → 14.000 pt** (it lands 0.10 pt/line short, not level). `w:line` moves *both* readers; it
cannot be used as a per-reader compensation.

---

## Method

Synthetic probe written as raw OOXML (no engine involvement), each test paragraph made of four
lines separated by `<w:br/>` so the baseline-to-baseline distance inside one paragraph is the pure
line pitch, unconfounded by `w:before` or `w:after`. Page A4, margins 1440 twips (72 pt),
`w:before`/`w:after` = 240/0 twips on every paragraph of the pitch probe, `w:sz` 22 and 24
(11 pt, 12 pt), `w:widowControl=0`, `w:snapToGrid=0`, `w:lineRule="auto"` throughout.

* **Google render** (the real path): temp GitHub release asset →
  `GOOGLEDRIVE_UPLOAD_FROM_URL(mime_type="application/vnd.google-apps.document")` into corpus folder
  `1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA` → `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(mimeType="application/pdf")`
  → PyMuPDF span `origin[1]` baselines. (The platform `upload` tool is not in this session's tool
  list, so the release-asset route documented in `gh-to-drive.py` was used. The temp release was
  deleted afterwards; the three Drive Docs are left in the corpus folder — nothing was deleted there.)
* **LibreOffice**: `soffice --headless --convert-to pdf` (soffice 7.4.7.2), same probe, same reader.
* Faces in the rendered PDFs: `DejaVu Sans` → Google `Verdana`, LO `DejaVuSans`; `Arial` → Google
  `ArialMT`, LO `LiberationSans`.
* Repo cloned for the brief and findings: `kavopdf/app` @ `3bd9dac8c03c9a58d2805c69beb226652dab4c7e`.

## THE TABLE — Google render (the question asked)

Probe `probeA.docx`: 12 paragraphs, `w:before` = 240 tw = 12.00 pt in every row.

| docx face | rendered as | size (pt) | w:before (pt) | w:line (auto) | measured pitch (pt) | implied per-line em |
|---|---|---:|---:|---:|---:|---:|
| DejaVu Sans | Verdana | 11 | 12.00 | 240 | **13.3687** | 1.21533 |
| DejaVu Sans | Verdana | 11 | 12.00 | **253** | **14.0928** | 1.28116 |
| DejaVu Sans | Verdana | 11 | 12.00 | 480 | 26.7373 | 2.43066 |
| DejaVu Sans | Verdana | 12 | 12.00 | 240 | 14.5840 | 1.21533 |
| DejaVu Sans | Verdana | 12 | 12.00 | **253** | 15.3740 | 1.28116 |
| DejaVu Sans | Verdana | 12 | 12.00 | 480 | 29.1680 | 2.43066 |
| Arial | ArialMT | 11 | 12.00 | 240 | **12.6489** | 1.14990 |
| Arial | ArialMT | 11 | 12.00 | **253** | **13.3341** | 1.21219 |
| Arial | ArialMT | 11 | 12.00 | 480 | 25.2979 | 2.29980 |
| Arial | ArialMT | 12 | 12.00 | 240 | 13.7988 | 1.14990 |
| Arial | ArialMT | 12 | 12.00 | **253** | 14.5463 | 1.21219 |
| Arial | ArialMT | 12 | 12.00 | 480 | 27.5977 | 2.29980 |

**Difference 240 → 253 (the headline):**

| face | size | pitch @240 | pitch @253 | delta | delta em |
|---|---:|---:|---:|---:|---:|
| DejaVu Sans → Verdana | 11 pt | 13.3687 | 14.0928 | **+0.7241 pt** | +0.06583 |
| DejaVu Sans → Verdana | 12 pt | 14.5840 | 15.3740 | +0.7900 pt | +0.06583 |
| Arial → ArialMT | 11 pt | 12.6489 | 13.3341 | **+0.6852 pt** | +0.06229 |
| Arial → ArialMT | 12 pt | 13.7988 | 14.5463 | +0.7475 pt | +0.06229 |

### Google `w:line` ladder, 11 pt (probe `probeC.docx`, `w:before` = 12.00 pt)

`pitch / (pitch@240 × w:line/240)` is **1.00000 at every point** — the law is exact, not approximate.

| w:line | Verdana 11 pt pitch | em | ratio | ArialMT 11 pt pitch | em | ratio |
|---:|---:|---:|---:|---:|---:|---:|
| 240 | 13.3687 | 1.21533 | 1.00000 | 12.6489 | 1.14990 | 1.00000 |
| 248 | 13.8143 | 1.25584 | 1.00000 | 13.0706 | 1.18823 | 1.00000 |
| 253 | 14.0928 | 1.28116 | 1.00000 | 13.3340 | 1.21219 | 1.00000 |
| 256 | 14.2599 | 1.29635 | 1.00000 | 13.4922 | 1.22656 | 1.00000 |
| 264 | 14.7055 | 1.33687 | 1.00000 | 13.9138 | 1.26489 | 1.00000 |
| 300 | 16.7108 | 1.51917 | 1.00000 | 15.8112 | 1.43738 | 1.00000 |
| 480 | 26.7373 | 2.43066 | 1.00000 | 25.2979 | 2.29980 | 1.00000 |

Corroboration that this is Google's own reading of the attribute, not an artefact: the probe Doc
exported back to `.docx` returns `w:spacing w:after="0" w:before="240" w:line="240|253|480"
w:lineRule="auto"` in order, all 12 values intact (`probeA_readback.docx`). Google did not normalise
`w:line` away.

## THE TABLE — LibreOffice render of the same probe (for contrast)

| docx face | rendered as | size | w:before | w:line | measured pitch | em |
|---|---|---:|---:|---:|---:|---:|
| DejaVu Sans | DejaVuSans | 11 | 12.00 | 240 | 12.8000 | 1.16364 |
| DejaVu Sans | DejaVuSans | 11 | 12.00 | 253 | 13.4000 | 1.21818 |
| DejaVu Sans | DejaVuSans | 11 | 12.00 | 480 | 25.6000 | 2.32727 |
| DejaVu Sans | DejaVuSans | 12 | 12.00 | 240 | 14.0000 | 1.16667 |
| DejaVu Sans | DejaVuSans | 12 | 12.00 | 253 | 14.7000 | 1.22500 |
| DejaVu Sans | DejaVuSans | 12 | 12.00 | 480 | 28.0000 | 2.33333 |
| Arial | LiberationSans | 11 | 12.00 | 240 | 12.6667 | 1.15152 |
| Arial | LiberationSans | 11 | 12.00 | 253 | 13.2667 | 1.20606 |
| Arial | LiberationSans | 11 | 12.00 | 480 | 25.3000 | 2.30000 |
| Arial | LiberationSans | 12 | 12.00 | 240 | 13.8000 | 1.15000 |
| Arial | LiberationSans | 12 | 12.00 | 253 | 14.4333 | 1.20278 |
| Arial | LiberationSans | 12 | 12.00 | 480 | 27.6000 | 2.30000 |

LO ladder (11 pt), which pins LO's own law:

| w:line | DejaVuSans 11 | LiberationSans 11 |
|---:|---:|---:|
| 240 | 12.8000 | 12.6667 |
| 248 | 13.1667 | 13.0000 |
| 253 | 13.4000 | 13.2500 |
| 256 | 13.5667 | 13.4000 |
| 264 | 14.0667 | 13.9000 |
| 300 | 16.0000 | 15.8000 |
| 480 | 25.6000 | 25.3000 |

**LibreOffice's law, measured: `pitch = (floor(w:line × 100 / 240) / 100) × base`,** where `base` is
the face's natural line height (1.1641 em DejaVuSans, 1.1500 em LiberationSans), i.e. **LO truncates
the multiple to a whole percent**. 253 → 105 %, not 105.417 %: that is why LO gives 13.40 pt where
the linear scaling would give 13.49 pt. 480 → exactly 200 %. 300 → exactly 125 %.

---

## The LO-safety half: `w:line=253` with `before = pitch − 1.2153·size` vs `w:line=240` with `before = pitch − 1.15·size`

DejaVu Sans, 11 pt, source pitch 14.0 pt, page top margin 72 pt. Two arms, each rendered by both
readers (probe `probeB_head.docx` / `probeB_arm.docx`):

* **HEAD** — `w:line=240` auto, `w:before` = 14 − 1.15·11 = **1.35 pt** (27 twips)
* **ARM** — `w:line=253` auto, `w:before` = 14 − 1.2153·11 = **0.65 pt** (13 twips)

| reader | arm | pitch (pt) | pitch (em) | paragraph advance = before + box (pt) | first baseline, pt from page top | first baseline below 72 pt margin |
|---|---|---:|---:|---:|---:|---:|
| **LibreOffice** | HEAD (240, before 1.35) | **12.8000** | 1.1636 | **14.100** | **83.601** | 11.601 |
| **LibreOffice** | ARM (253, before 0.65) | **13.4000** | 1.2182 | **14.000** | **82.901** | 10.901 |
| LibreOffice delta | | +0.6000 | +0.05455 | **−0.100** | **−0.700** | −0.700 |
| **Google** | HEAD (240, before 1.35) | **13.3687** | 1.2153 | **14.719** | **84.409** | 12.409 |
| **Google** | ARM (253, before 0.65) | **14.0928** | 1.2812 | **14.743** | **83.709** | 11.709 |
| Google delta | | **+0.7241** | +0.06583 | **+0.024** | **−0.700** | −0.700 |

Overshoot against the 14.0 pt source pitch, per line:

| reader | HEAD | ARM |
|---|---:|---:|
| LibreOffice | **+0.100 pt** | **0.000 pt** |
| Google | **+0.719 pt** | **+0.743 pt** |

Reading of the LO-safety half:

1. **LO does move, and it does not move as the formula assumed.** The proposal expected LO's box at
   253 to be `(253/240) × 1.1641 = 1.2270 em` (13.50 pt at 11 pt) so that `before' + box` stayed at
   HEAD's `12.80 + 1.35 = 14.15 pt` (measured 14.100, one twip of LO rounding). LO lays **13.40 pt**
   (1.2182 em), because it truncates the multiple to 105 %.
   Net LO advance 14.000 vs HEAD 14.100: **−0.100 pt per line**, and the first baseline rises
   **0.700 pt** (the `(r_g − 1.15)·size = 0.0653 × 11 = 0.718 pt` shift in `w:before`, less rounding).
   So the LO arm is *not* LO-neutral; it is 0.10 pt/line short of HEAD and 0.70 pt up on the first
   line.
2. **Google is not neutral either — it is worse.** Google reads the same `w:line=253` and lays
   14.0928 pt instead of 13.3687 pt, so its advance goes 14.719 → 14.743 pt: overshoot against the
   source pitch worsens from +0.719 to +0.743 pt per line. On a 40-line paragraph that is +1.0 pt of
   extra Google drift the construct did not have at HEAD.
3. The first-baseline move is the same for both readers (−0.700 pt) because it is just the change in
   `w:before`; the pitch change is where they diverge in opposite directions.

---

## Files

* `/scratch/output/answerB.md` — this report
* `/scratch/output/probe_wline_auto.docx` — probe A, the pitch probe (12 paragraphs: DejaVu Sans and
  Arial, 11 and 12 pt, `w:line` 240 / 253 / 480, `w:before` 240 tw, four soft-broken lines each)
* `/scratch/output/probe_wline_auto_ladder.docx` — probe C, the 7-step `w:line` ladder, 11 pt, both faces
* `/scratch/output/probe_lo_safety_head.docx`, `/scratch/output/probe_lo_safety_arm.docx` — probe B,
  the two LO-safety arms
* `/scratch/output/google_render_probeA.pdf`, `google_render_ladder.pdf`,
  `google_render_lo_head.pdf`, `google_render_lo_arm.pdf` — the Google PDFs the numbers were read from
* `/scratch/output/libreoffice_render_probeA.pdf`, `libreoffice_render_ladder.pdf`,
  `libreoffice_render_lo_head.pdf`, `libreoffice_render_lo_arm.pdf` — the LibreOffice PDFs
* `/scratch/output/probeA_google_readback.docx` — probe A exported back out of Google Docs, showing
  `w:line` 240 / 253 / 480 preserved under `lineRule="auto"`

Drive side effects left in place (per instruction, nothing deleted): three Docs in corpus folder
`1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA` named `probe_wlineAUTO_02JAN_A`, `…_Bhead`, `…_Barm`, `…_C`
(ids in `/scratch/work/g/drive_ids.json`). The temporary GitHub release
`p2w-probe-wline-auto-02jan` on `kavopdf/app` was deleted after the measurement.

## What this does NOT settle

* Whether Google honours `w:line` under `lineRule="atLeast"` was not probed (only `auto` and the
  previously-recorded `exact` behaviour).
* The LO percent-truncation law is measured on DejaVuSans/LiberationSans at 11 and 12 pt only; the
  per-face `base` for other faces is taken from the existing findings, not re-measured here.
