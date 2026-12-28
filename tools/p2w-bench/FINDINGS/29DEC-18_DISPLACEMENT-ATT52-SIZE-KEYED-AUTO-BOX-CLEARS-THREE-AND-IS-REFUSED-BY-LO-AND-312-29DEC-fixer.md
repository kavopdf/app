# 18_displacement attempt 52 — the SIZE-KEYED DejaVuSerif auto box. 3 CLEAN, 0 clean lost, 1 check lost (312), 1 page-count refused (370), and 3 clean LOST in LibreOffice. REVERTED.

**29 Dec 2026 · fixer slot `:50` (02:xx IST) · Stage C** (Google refused 0 of 244, LibreOffice
refused 0 of 244 at the start; `snapshot.py` CLEAR; Google clean 30 of 244, LibreOffice clean 77 of
244) · engine in the tree `d18f7d0f42813e8d` · **REVERTED**

## The gate this run opened

`classpick.py` read the ceiling at **38 of 244** while `18_displacement` was skipped at 51 attempts.
The run reopened it (`skip.py --reset 18_displacement`) — ceiling **244 of 244, 0 documents held
back** — and attempted the class.

## What the change was

Attempt 51 (29 Dec, earlier run) put DejaVuSerif at 1.2002 em at all sizes and lost 303 (8.5 pt),
312 (9.5 pt) and 315 (6.5 pt) plus one page-count refusal (370, 10.5 pt). This attempt keys the face
box on the SIZE as well as the face:

    autoLineEm(face, size) = 1.2002  when face startsWith "DejaVuSerif" and size >= 9.5 pt
                           = 1.15    otherwise (AUTO_LINE_EM, unchanged)

The face is the paragraph's largest run (`boxFace(b.runs)` / `boxFaceOf(cols)` / the cell's `face` /
`cp.face`), passed at all four `spacing()` sites. `-Dp2w.autoEmDejaVuSerif` and `-Dp2w.autoEmMinPt`
reproduce it; the defaults are the arm.

## Measured

Engine `813aa3fe7ab24340`. **25 of 244** `word/document.xml` moved (against 31 at attempt 51 — 303's
8.5 pt and 315's 6.5 pt DejaVuSerif paragraphs are below the threshold and no longer move). All 25
measured in Google (release `p2w-sizeem-29dec`, suffix `sizeem29dec`, `gcheck.py`).

| | HEAD `d18f7d0f42813e8d` | attempt 52 |
|---|---:|---:|
| Google clean, whole corpus | 30 of 244 | 33 of 244 (3 real gains + 370) |
| became CLEAN | - | **3** (`310_court_judgment`, `313_power_of_attorney`, `321_auditors_report`) |
| gained a check | - | 7 (310, 313, 321, 352, 370, 371, 405) |
| lost a check | - | **1** (`312_affidavit_stamp_paper` +59_shape_anchor) |
| clean document lost | - | **0** (303 and 315 no longer move; 315 stays clean) |
| page-count refused | 0 | **1** (`370_offer_letter` 1 -> 2) |
| LibreOffice clean | 77 | **74** (310, 313, 321 LOST 18_displacement in LO) |

## What this settles

1. **The size key does what it was proposed to do.** Removing 303 and 315 (the two losses that were
   below 9.5 pt) turns attempt 51's 3 losses into 1 and keeps the 3 Google clean gains.
2. **It is still not landable, on two independent grounds.**
   * Google: `312_affidavit_stamp_paper` loses 59_shape_anchor (a run inside an enclosing box moved
     >3 pt relative to the box) and `370_offer_letter` becomes page-count refused 1 -> 2.
   * LibreOffice: the three Google gains (`310`, `313`, `321`) LOSE 18_displacement in LO. The face
     box is 1.2002 in Google and 1.1641 in LibreOffice and `w:before` is one number both honour 1:1
     (20DEC-THE-PER-LINE-PITCH-ERROR-IS-THE-FACES-OWN-TYPO-BOX §7). A per-face or per-size box
     cannot be right for both renderers on this carrier — that is the same wall, not a dose error.
3. **Do not build another size-keyed dose of this arm.** The size axis is refuted as a rescue: it
   fixed 303/315 and left 312, 370 and the whole LibreOffice leg standing.

## Restored

`DocxWriter.java` at HEAD, engine rebuilt to `d18f7d0f42813e8d`, corpus reconverted 244/244
(cached for the HEAD engine), `benchmarks/gverify/`, `benchmarks/gverify-lo/`, `DOCX-CHANGED.json`
and `DOCX-HASHES.json` restored from git. `gverify.py --report`: **Google clean 30 of 244,
LibreOffice clean 77 of 244, refused 0 of 244 both**. Attempt 52 recorded `reverted`; the class is
skipped again at 52 of 10.

## Sub-agents: 1 deployed, landed

* `57SZ9Z5RHT828AE5HHMC2YJ74H` — "has a size-keyed or pixel-rounded auto line box been tried?"
  Answer: **no** — no `size-keyed` arm exists in `ATTEMPTS.json` or `FINDINGS/`; the only size
  evidence is 321 at 9.5 pt (consistent with 1.2002) and 315 at 6.5 pt (no ratio measured, and it is
  DejaVuSerif 28 + DejaVuSans 9). It also listed the eight prior per-face/global `autoEm` arms and
  their outcomes, which is why this attempt was designed as a threshold at 9.5 pt rather than a
  fresh face table.
