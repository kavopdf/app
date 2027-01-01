# Google Docs line-box em (r_g) per font face — kavopdf PDF→DOCX engine

**Source tree:** `github.com/kavopdf/app` cloned at commit `315eaacc6c519dacda91b5dbdbd187050205dd3c`
(2027-01-01 10:34 UTC). Read-only; nothing in the repository was modified.

**What is being replaced:** `tools/p2w-bench/linebox.py:87` `F_FACTOR = 11.5` (1.15 em, hard-coded for
every face), and `DocxWriter.AUTO_LINE_EM` at `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:322-323`
(default 1.15). `LINE_FACTOR = 1.15f` is at `DocxWriter.java:243`.

**Definition of r_g used here:** the box Google Docs lays for one line of a face, as a multiple of the
font size. In Google's terms: a `w:line="240" w:lineRule="auto"` paragraph advances `r_g * w:sz`; a
`w:lineRule="exact"` paragraph is charged `max((w:line/240) * r_g * size, 0.069 * size)` (the floor is
`HAIRLINE_EM = 0.069f`, `DocxWriter.java:288`).

---

## THE TABLE

"Measured-in-Google" = the number was read off a Google Docs render (Drive upload → convert → PDF
export → baseline pitch). "inferred" = derived from the font file's hhea/OS-2 tables or from a
LibreOffice render, never from a Google render. "conflicting" = two Google sources, or a Google source
and the engine's own table, disagree.

| # | face name | r_g | exact source (file:line) | how it was measured | confidence |
|---|---|---|---|---|---|
| 1 | **Arial** | **1.1499** | `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:625, 786, 765`; measured at `tools/p2w-bench/FINDINGS/18disp-B-FINDINGS-03DEC-agent.md:92` (table row) and `:80` | Google, 03 Dec: 240ths block, sizes 20 pt and 9 pt, `w:before=0`, one Drive render; `22.998/20 = 10.349/9 = 1.1499`. Re-measured Google 17 Dec at 20 pt = **1.1500** (`tools/p2w-bench/FINDINGS/17DEC-THE-CHARGE-ARM-IS-DOUBLE-COUNTED-…-17DEC-relay.md:58`) and Google 01 Jan, 50 cells at 6–20 pt = **1.1499** (`tools/p2w-bench/FINDINGS/18_dlinebox-em-01-GOOGLE-LINE-BOX-PER-FACE-AND-SIZE-50-CELLS-01JAN-agent.md:14`) | **conflicting** — three Google measurements agree on 1.1499/1.150, but the *same* exported face (ArialMT) is recorded at **1.200** for four other written names (see (a)) |
| 2 | **Times New Roman** | **1.1499** | `DocxWriter.java:626, 787, 766`; measured at `18disp-B-FINDINGS-03DEC-agent.md:91` | Google, 03 Dec, same probe (table row "Times New Roman 1.1499"). Confirmed Google 17 Dec at 20 pt = **1.150** (`…-17DEC-relay.md:33`), Google 01 Jan 50-cell = **1.1499** (`…50-CELLS-01JAN-agent.md:15`), and Google 13 Dec on `newsletter-3col` = **1.149** (n=22) (`tools/p2w-bench/FINDINGS/13DEC-GOOGLE-DISCARDS-W-LINE-ON-EXACT-AND-R-IS-1.55-ON-DEVANAGARI-agent.md:49`) | **measured-in-Google** (four independent probes agree) |
| 3 | **Courier New** | **1.1328** | `DocxWriter.java:568` (auto branch), `:627` (exact branch); measured at `18disp-B-FINDINGS-03DEC-agent.md:89` | Google, 03 Dec, same probe (table row "Courier New 1.1328"). Independently confirmed Google 20 Dec from a real document: `legal-pleading-us-01` lays 0.172 pt/line under 1.15 em at 10 pt → `1.15 − 0.0172 = 1.1328` (`tools/p2w-bench/FINDINGS/20DEC-THE-PER-LINE-PITCH-ERROR-IS-THE-FACES-OWN-TYPO-BOX-20DEC-fixer.md:37-45`); also the hhea/win box of its metric clone LiberationMono (`:47`) | **measured-in-Google** |
| 4 | **DejaVuSerif** | **1.2002** (engine constant) / **1.2000** (Google probe) | `DocxWriter.java:393` (`BOXEXACT_EM = 1.2002f`), used at `:554, 609, 668`; Google 01 Jan = 1.2000 at `…50-CELLS-01JAN-agent.md:13`; 20 Dec typo-box derivation at `20DEC-…-20DEC-fixer.md:72-78` | 20 Dec: DejaVuSerif's OS/2 *typo* box `(1556 − (−492) + 410)/2048 = 1.2002`, matched to a measured 0.50 pt/line on `310_court_judgment` and `313_power_of_attorney` at 10 pt. Google 01 Jan: 10 sizes, 1.2000. Google 13 Dec on `363_warranty_card` = **1.200** (×5 identical) (`13DEC-GOOGLE-DISCARDS-…:44`) | **conflicting** — 1.2002 vs 1.2000 vs 1.200; LibreOffice lays 1.1641 (`DocxWriter.java:395`, `LO_BOX_EM`) |
| 5 | **DejaVuSans** | **1.215** (engine) / **1.2153** (Google) | `DocxWriter.java:610, 669, 794`; Google 01 Jan = 1.2153 at `…50-CELLS-01JAN-agent.md:12`; Google 17 Dec = 1.215 at `…-17DEC-relay.md:35` | Google, 17 Dec 11 pt probe (substituted face in the export: **Verdana**), and Google 01 Jan 50 cells at 6–20 pt = 1.2153. Google 13 Dec on `300_prescription_rx` = 1.216 / 1.215 / 1.215 / 1.215 (`13DEC-GOOGLE-DISCARDS-…:40-43`) | **measured-in-Google** |
| 6 | **DejaVuSansMono** | **1.215** (engine) / **1.2153** (Google) | `DocxWriter.java:611, 669, 795`; Google 01 Jan = 1.2153 at `…50-CELLS-01JAN-agent.md:12` | Google, 01 Jan 50-cell probe, same row as DejaVuSans (substituted face: Verdana) | **measured-in-Google** |
| 7 | **NotoSerifDevanagari** | **1.5550** | `PATCHES/17DEC-exact-line-face-box-PREPARED-NOT-MEASURED-IN-GOOGLE.patch:38`; measured Google at `…-17DEC-relay.md:39` and `tools/p2w-bench/FINDINGS/17DEC-THE-CHARGE-ARM-IS-DOUBLE-COUNTED-…-17DEC-relay.md:51` | Google, 17 Dec, 20 pt two-paragraph probe, `w:line=240 auto`, `w:before=0`: pitch 31.10 pt. Confirmed on `script-devanagari-heavy-08` at 11 pt: 47.16 pt advance on 601 tw before = **1.556** (`…-17DEC-relay.md:44`); 5 identical advances at 13 Dec (`13DEC-GOOGLE-DISCARDS-…:46,47`) | **measured-in-Google** |
| 8 | **NotoSansDevanagari** | **1.3040** | patch `:39`; measured Google at `…-17DEC-relay.md:38` and `…17DEC-THE-CHARGE-ARM-IS-DOUBLE-COUNTED-…:52` | Google, 17 Dec, 20 pt probe: pitch 26.08 pt | **measured-in-Google** (LibreOffice lays 1.3036, `DocxWriter.java:1684`) |
| 9 | **NotoSans** | **1.3620** | patch `:58`; measured Google at `…-17DEC-relay.md:37` and `…17DEC-THE-CHARGE-ARM-…:55` | Google, 17 Dec, 20 pt probe: pitch 27.24 pt | **measured-in-Google** (LibreOffice lays 1.3636, `DocxWriter.java:1686`) |
| 10 | **NotoSansTelugu** | **1.3520** | patch `:52`; measured Google at `…17DEC-THE-CHARGE-ARM-…:53` | Google, 17 Dec, 20 pt probe: pitch 27.04 pt | **measured-in-Google** |
| 11 | **NotoSansTamil** | **1.2400** | patch `:41`; measured Google at `…17DEC-THE-CHARGE-ARM-…:54` | Google, 17 Dec, 20 pt probe: pitch 24.80 pt | **measured-in-Google** |
| 12 | **NotoSerifTamil** | **1.5610** | patch `:40`; measured Google at `…-17DEC-relay.md:40` | Google, 17 Dec, 20 pt probe: pitch 47.17 pt (and `DocxWriter.java:1685` carries LibreOffice's 1.5586) | **conflicting** — the 19 Dec spec (`tools/p2w-bench/FINDINGS/19DEC-CELL-WRAP-CHARGE-SPEC-FOR-THE-PAGE-FIT-19DEC-agent.md:22`) records it as "LibreOffice-measured only, 1.5586", which the 17 Dec Google probe contradicts |
| 13 | **NotoSerif** | **1.2000** (Google substitutes ArialMT) | measured Google at `…17DEC-THE-CHARGE-ARM-…:56` (pitch 24.00 pt at 20 pt); Google 13 Dec on Prakashan = **1.200** (`13DEC-GOOGLE-DISCARDS-…:50`) | Google, 17 Dec probe: the written name `NotoSerif` is not a face Google has, so the box laid is ArialMT's | **conflicting** — the prepared patch table assigns it **1.3620** (patch `:59`), which the 17 Dec finding itself says to remove as "the generic fallback face's box, not a measured Google behaviour" (`tools/p2w-bench/FINDINGS/17DEC-THE-GOOGLE-LINE-BOX-IS-A-FACE-PROPERTY-…-17DEC-relay.md:96`) |
| 14 | **CMR10** | **1.2360** (Google substitutes OldStandardTT) | measured Google at `…17DEC-THE-CHARGE-ARM-…:57` (pitch 24.72 pt at 20 pt); also quoted at `FINDINGS/22DEC-CELLBOX-PITCH-INVARIANT-NOT-LANDED-22DEC-relay.patch:40` | Google, 17 Dec, 20 pt probe: exported face `OldStandardTT-Regular` | **measured-in-Google** (as the substitute; the engine has **no** table entry for CMR10) |
| 15 | **Noto Naskh Arabic** | **1.73** | `DocxWriter.java:1875-1876` (comment, the only record) | Google, 12 Dec, on `77_arabic_rtl_document`: 21 lines of 11 pt cost 134 pt more than the sheet | **conflicting** — the prepared patch's hhea value is **1.7030** (patch `:51`), never measured in Google |
| 16 | **Noto Nastaliq Urdu** | **2.5000** (patch, declared) — "not measured" in Google | patch `:55`; `ATTEMPTS.json` `/00_page_count/history[23]/reason` claims 2.500 "measured in Google 19 Dec"; contradicted by `tools/p2w-bench/FINDINGS/19DEC-CELL-WRAP-CHARGE-SPEC-…-19DEC-agent.md:20, 162` ("NOT MEASURED IN GOOGLE — the 2.1 em is the pitch the source page drew") | declared hhea, no Google probe on record | **conflicting** (and the face is only ever written hyphenated — see (c)) |
| 17 | **NotoSansArabic** | **2.1120** | patch `:53` | declared hhea `(asc − desc + gap)/upem` from the font file; **not measured in Google** | **inferred** |
| 18 | **Liberation Serif** | **1.1517** (LO) / **1.200** (Google) / **1.277** (calibrate.py) | `DocxWriter.java:1688` (LO 1.1517); Google 1.200 at `…-17DEC-relay.md:34`; 1.277 at `tools/p2w-bench/calibrate.py:31-32` and quoted at `DocxWriter.java:262` | Google 17 Dec 20 pt probe: written as `Liberation Serif`, exported as **ArialMT**, pitch 43.20 pt → 1.200. LibreOffice lays 1.1517. calibrate.py's 1.277 is a 10 pt `w:line` sweep ratio | **conflicting** — three numbers; and the engine never writes this name (`BASE14` maps it to "Times New Roman", `DocxWriter.java:12784`) |
| 19 | **Liberation Sans** | **1.1509** (LO) / **1.200** (Google) | `DocxWriter.java:1689`; Google 1.200 at `…-17DEC-relay.md:35` | Google 17 Dec probe: exported as ArialMT, pitch 43.20 pt → 1.200. LibreOffice lays 1.1509 | **conflicting** — and never written by the engine (`BASE14` maps it to "Arial", `DocxWriter.java:12782`) |
| 20 | **Georgia** | **1.1362** | `18disp-B-FINDINGS-03DEC-agent.md:90` | Google, 03 Dec, 240ths probe at 20 pt and 9 pt | **measured-in-Google** — **not in any engine table** (added in attempt 67, reverted) |
| 21 | **Calibri** | **1.2207** | `18disp-B-FINDINGS-03DEC-agent.md:93` | Google, 03 Dec, same probe | **measured-in-Google** — **not in any engine table**; reaches documents only through `w:styles.xml` `docDefaults` |
| 22 | **Helvetica** | **1.2602** | `18disp-B-FINDINGS-03DEC-agent.md:94` | Google, 03 Dec, same probe | **measured-in-Google** — **not in any engine table**; the engine renames Helvetica → "Arial" (`DocxWriter.java:12774`), so it charges 1.1499 for it |
| 23 | **Effra / Effra-Medium** | **not measured** | census at `FINDINGS/17DEC-THE-FACE-TABLE-MISSES-HALF-THE-CORPUS-ON-ITS-OWN-KEYS-17DEC-agent.md:13-14, 37` | no Google render on record | **not measured** |
| 24 | **CMEX10, CMMI10, CMR8, CMSY10, CMSY8, CMR6, F34, F36** | **not measured** | `17DEC-THE-FACE-TABLE-MISSES-HALF-THE-CORPUS-…:16, 38`; "not established" at `…-17DEC-relay.md:82` | none | **not measured** |
| 25 | **Webdings, ZapfDingbats, Noto-Sans-Symbols2** | **not measured** | `17DEC-THE-FACE-TABLE-MISSES-HALF-THE-CORPUS-…:13-14` | none | **not measured** |
| 26 | **Lohit-Devanagari / -Bengali / -Gurmukhi** | **not measured** | `tools/p2w-bench/FINDINGS/ATLEAST-PER-LINE-VS-PER-PAGE-AUDIT-OF-THE-14DEC-CONCLUSION-14DEC-agent.md:46` | none | **not measured** |
| 27 | the 12 remaining Noto faces in the prepared patch (`NotoSerifBengali 1.5940, NotoSansBengali 1.3250, NotoSerifKannada 1.6200, NotoSansKannada 1.3490, NotoSerifGujarati 1.4470, NotoSansGujarati 1.3040, NotoSerifGurmukhi 1.4340, NotoSansGurmukhi 1.3040, NotoSerifTelugu 1.3520, NotoSerifMalayalam 1.2470, NotoSansMalayalam 1.2470, NotoSansOriya 1.3620`) | as listed | `PATCHES/17DEC-exact-line-face-box-PREPARED-NOT-MEASURED-IN-GOOGLE.patch:42-57` | declared `(hhea.ascender − hhea.descender + hhea.lineGap) / head.unitsPerEm` read from the font file on the pod; **never measured in Google** | **inferred** |
| 28 | **Verdana** (as a written face) | **not measured** | — | only known as the face Google substitutes *for* DejaVuSans/DejaVuSansMono, at 1.2153 | **not measured** |

### Notes that belong to the table

* `GOOGLE_LINE_EM = 1.18f` (`DocxWriter.java:254`) is **not** a face value. It is one measurement of one
  13 pt Latin run on `41_coloured_headings_white_bg` (glyph box 61.9..77.2 pt = 15.3 pt = 1.18 em) —
  the javadoc at `DocxWriter.java:246-253`.
* `LO_BOX_EM = 1.1641f` (`DocxWriter.java:395`) is LibreOffice's box, not Google's.
* `loFaceEm` (`DocxWriter.java:1681-1692`) is entirely a **LibreOffice** table (1.3036 / 1.5586 / 1.3636 /
  1.1517 / 1.1517 / 1.1509) and must not be reused for r_g.
* The 03 Dec six-face measurement (`18disp-B-FINDINGS-03DEC-agent.md:86-94`) is the only place the
  engine's Arial / Times New Roman / Courier New numbers were taken; rows 20–22 of the table above come
  from the same probe and were **not** put into the engine.
* calibrate.py's "0.9583 at 10 pt Arial, 1.049 Courier New, 1.170 Times, 1.223 Helvetica, 1.277
  Liberation Serif" (`tools/p2w-bench/calibrate.py:31-32`) are **ratios of rendered advance to asked
  advance** at a fixed `w:line`, not em values. They are quoted as if they were `r` at
  `DocxWriter.java:262` and in `FINDINGS/THE-AUTO-BOX-IS-THE-FACES-OWN-LINE-HEIGHT-…-11DEC-fixer.md:136-137`.
  For Arial the three listed ratios are exactly proportional to size (0.9583 × 14/10 = 1.3417,
  × 20/10 = 1.9167), which is what a fixed-`w:line` ratio does and an em value cannot. **Treat these five
  numbers as not being r_g at all.**

---

## (a) Faces where two sources disagree

1. **Arial — 1.1499 vs 1.200.** Google-measured 1.1499 three times (03 Dec, 17 Dec as "1.1500", 01 Jan)
   against 1.200 measured on Liberation Serif/Sans (17 Dec), DejaVuSerif (13 Dec, 01 Jan) and Noto-Serif
   (13 Dec) — **all of which export as the same face, ArialMT**. The 01 Jan 50-cell probe contains the
   contradiction inside itself: `DejaVuSerif → ArialMT = 1.2000` on line 13 and `Arial → ArialMT = 1.1499`
   on line 14. The conflict is flagged in the record at
   `tools/p2w-bench/FINDINGS/29DEC-18_DISPLACEMENT-ATT50-51-…-29DEC-fixer.md:101`
   ("flagged the conflicts (Arial 1.150 vs 1.200; Liberation Serif 1.200 vs 1.277)").
2. **Liberation Serif — 1.200 (Google) vs 1.277 (calibrate.py) vs 1.1517 (LibreOffice).**
3. **DejaVuSerif — 1.2002 (typo box) vs 1.2000 (Google 01 Jan) vs 1.200 (Google 13 Dec) vs 1.1641 (LO).**
   The engine's `BOXEXACT_EM` is the 1.2002 typo box, not a Google render, though it was *validated*
   against a Google render.
4. **NotoSerif — 1.200 (Google, via ArialMT) vs 1.3620 (the prepared patch's own table).**
5. **NotoSerifTamil — 1.561 (Google 17 Dec) vs "LibreOffice-measured only, 1.5586" (19 Dec spec).**
6. **Noto Naskh Arabic — 1.73 (Google 12 Dec) vs 1.7030 (patch, hhea).**
7. **Noto Nastaliq Urdu — 2.500 claimed as "measured in Google 19 Dec" in `ATTEMPTS.json` vs
   `19DEC-CELL-WRAP-CHARGE-SPEC-…:20,162` saying it is measured nowhere, with 2.1 em being the pitch the
   *source page drew*.**
8. **NotoSerifDevanagari — 1.5550/1.555 (Google) vs 1.552 (LO atLeast probe) vs 1.55 (LO ratio sweep)**;
   the LO values are in
   `tools/p2w-bench/FINDINGS/ATLEAST-PER-LINE-VS-PER-PAGE-AUDIT-…-14DEC-agent.md:21-23`.
9. **Courier New — 1.1328 (Google 03 Dec, and the 20 Dec pitch derivation) vs 1.049 (calibrate.py)** —
   the second is a ratio, not an em.
10. **Helvetica — 1.2602 (Google 03 Dec) vs 1.223 (calibrate.py) vs 1.164 (13 Dec atLeast table)**; the
    engine sidesteps this by renaming Helvetica to Arial at `DocxWriter.java:12774`.

## (b) Google font substitutions that change the answer

A table keyed on the **written** name is wrong for every face Google does not have — the box laid is the
substitute's:

1. **DejaVuSans / DejaVuSansMono → Verdana (1.2153).** The 1.215 the engine carries is Verdana's box.
2. **DejaVuSerif → ArialMT (1.2000).**
3. **NotoSerif → ArialMT (1.2000)**, *not* NotoSerif's own 1.3620. This is the single most dangerous
   substitution in the record (`…17DEC-THE-CHARGE-ARM-…:56`).
4. **CMR10 → OldStandardTT-Regular (1.2360).** `eq-matrix-05` is 220 runs of CM faces.
5. **Liberation Serif / Liberation Sans → ArialMT (1.200)** when written literally — but the engine maps
   them to "Times New Roman" and "Arial" (`BASE14`, `DocxWriter.java:12782, 12784`), so it never emits
   those names and this 1.200 is a measurement of a name the engine does not write.
6. **Helvetica → Arial** by the engine's own `BASE14` (`DocxWriter.java:12774`), which charges 1.1499 for
   a name Google measures at 1.2602.
7. **`Noto-Serif`, `Noto-Sans`, `Noto-Serif-Devanagari`, `DejaVu-Sans-Mono`, `Noto-Nastaliq-Urdu`**
   (the hyphenated names `Prakashan_Print_Fidelity_Handbook` actually emits) are **not normalised by
   `faceName`** — `DocxWriter.java:12704-12767` strips subset tags and the listed style suffixes only —
   so any `switch` on "NotoSerif"/"DejaVuSansMono" returns the default for them. See
   `FINDINGS/17DEC-THE-FACE-TABLE-MISSES-HALF-THE-CORPUS-ON-ITS-OWN-KEYS-17DEC-agent.md:29-35`.
8. **Calibri** reaches every one of the seven refused documents through `word/styles.xml` `docDefaults`
   and never through a run (`…-MISSES-HALF-THE-CORPUS-…:39-41`), so a run-keyed table cannot see it.

## (c) Faces the engine has NO measured box for

* **Effra / Effra-Medium** — 3564 of 4069 runs in `041122-Account_Opening_Form` and 3543 of 4093 in the
  fillable form. Never measured in Google.
* **The CM family** — `CMEX10` (168 runs), `CMR10` (129 — measured only as its OldStandardTT substitute),
  `CMMI10` (84), `CMR8` (51), `CMSY10` (18), `F34` (39), `F36`. All of `eq-matrix-05`'s 220 runs.
* **`Noto-Sans-Symbols2`, `Webdings`, `ZapfDingbats`.**
* **`Calibri`** (1.2207 measured 03 Dec, in no table), **`Georgia`** (1.1362), **`Helvetica`** (1.2602) —
  measured but absent from every engine table.
* **`Verdana`** as a written face — only known as DejaVuSans's substitute.
* **`Lohit-Devanagari`, `Lohit-Bengali`, `Lohit-Gurmukhi`** — the Lohit faces the corpus uses.
* **`NotoSansDevanagari` / `NotoSans` as written in the corpus's hyphenated form** (see (b)7).
* **The 12 patch-only Noto faces** (Bengali, Kannada, Gujarati, Gurmukhi, Oriya, Malayalam, Serif
  Telugu, and the four Arabic/Urdu ones) carry a **declared hhea** value and no Google measurement.
* **`Noto Nastaliq Urdu`** — no Google measurement on record (row 16).

---

## Practical consequence for the fixer pass

The only numbers that are *both* Google-measured and *not* contradicted by another Google measurement are:
**Times New Roman 1.1499, Courier New 1.1328, DejaVuSans / DejaVuSansMono 1.2153, NotoSerifDevanagari
1.5550, NotoSansDevanagari 1.3040, NotoSans 1.3620, NotoSansTelugu 1.3520, NotoSansTamil 1.2400,
NotoSerifTamil 1.5610, CMR10→OldStandardTT 1.2360.**

**Arial 1.1499 and DejaVuSerif 1.200 are the two the table must not commit to without one more probe** —
each is Google-measured, and each is contradicted by a Google measurement of the same exported face.
