# 18_displacement, attempt 97 (31 Dec 2026): the attempt-95 face-box construct widened from
# ctx.inColumn to every paragraph — 1 gain, 4 losses, REFUTED and reverted

Built, converted, measured in Google on the 84 documents whose `word/document.xml` moved, and
reverted. Tree, corpus and store are back at HEAD `7e2fef3ec862abd5`. Google clean 45 of 244,
LibreOffice 79, refused 0 / 0.

## 0. Where the run started

Stage C: `gverify.py --report` google refused 0 of 244, libreoffice refused 0 of 244;
`snapshot.py` CLEAR (68 frozen, 0 still open); `classpick.py` suggests `18_displacement`
(190 documents, 47 one check from clean). `selfcheck.py` 221 tools, 5 start, 0 broken.

## 1. What was built

Attempt 95 (b129dfa83) added the face-box construct (`autoBoxFaceEm`, Arial/TNR 1.1499,
boxTw = round(1.1499 * halfPointsDown(size)/2 * 20), floor decision kept at HEAD's box) and
scoped it to `ctx.inColumn` (column-page table cells). Two sub-agent censuses this run:

* **scope census (agent 1, built and diffed the real documents)**: of the 47 solo-18 documents,
  **24 change** when the construct is passed for every paragraph — 163 paragraphs, all in the
  BODY flow (Arial/TNR, 6.0-15.0 pt).
* **face census (agent 2, from the committed Google store's own out_runs)**: the DejaVuSerif /
  DejaVuSans face box (1.2002 / 1.215) reproduces the measured per-line drift to <0.5% on five
  documents (301, 302, 303, 342, 374), is refuted on 316, 370 (0.3x) and 365 (2-6x), and
  Courier New has no measurable data. So the face table was NOT widened this run.

The change was one line at each of the two call sites: `ctx.inColumn ? autoBoxFaceEm(p, …) : 0f`
-> `autoBoxFaceEm(p, …)` (DocxWriter.java:7124, :8215). Engine f780ecade76869e9, 244/244
converted, **84 of 244 `word/document.xml` moved**, all 84 rendered in Google
(release p2w-att96-scope-31dec, suffix att96scope).

## 2. Google, before -> after (every document that changed a verdict)

| document | before | after | |
|---|---|---|---|
| `61_two_col_abstract_spanning` | 41/42, n_out 26, med -3.3 | **42/42 CLEAN**, n_out 0, med -1.6 | GAIN |
| `70_magazine_drop_cap_photo_caption` | **42/42 CLEAN** | 41/42, n_out 16, med 3.6 | **LOST CLEAN** |
| `balance-sheet-and-profit-loss` | 46/47 (18_displacement) | 45/47 (+44_header_footer, worst_dy 40 -> 192) | worse |
| `landscape-page-inside-portrait-document` | 46/47 (18_displacement) | 45/47 (+44_header_footer) | worse |
| `newspaper-2col-fullwidth-headline` | 39/42 | 38/42 (+46_text_crossing_rule) | worse |

Clean **45 -> 45** counting only the four losses against the one gain: 45 - 4 + 1 = **42**.
Page-count refusals **0**. 0 other documents moved a verdict.

## 3. The mechanism, and why it fails

The changed paragraphs are the ones where the half-point floor bites (8.8 -> written 8.5,
9.2 -> written 9.0). On 61 the arm's `w:before` +7 twips (0.35 pt/line) is exactly the deficit:
n_out 26 -> 0. On 70 the same construct +5 twips (0.25 pt/line) makes a clean document fail:
med_dy 0.7 -> 3.6, n_out 0 -> 16 — an over-correction of about 0.15 pt/line over ~24 lines.

So Google's box is **not** a constant 1.1499 em at every w:sz. On 70 (TNR, w:sz=18) HEAD's
`1.15 * size` box was already exact; the written-size box overshoots. A box quantised to a
0.1 pt grid fits both measurements (8.5 -> 9.8 pt, 9.0 -> 10.5 pt) and is the next thing to
measure with a synthetic probe (TNR at sz 16/17/18/19/20, one Drive round trip) before any
further box arm is built.

## 4. Numbers this run leaves

Google clean **45 of 244**; LibreOffice **79 of 244**; refused **0 / 0**; .txt 243 of 244.
Attempt 97 recorded as **reverted**, 84 of 244 moved, 1 completed, 4 lost (1 of them clean).
