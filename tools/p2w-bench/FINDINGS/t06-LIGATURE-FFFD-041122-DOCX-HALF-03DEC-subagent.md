# T06 — the `.docx` half of `041122-Account_Opening_Form`'s 127

**Measured 3 Dec 2026, read-only, on a fresh pod.** Source: `/scratch/work/p2w/corpus/041122-Account_Opening_Form.pdf`
(9 pages, 2.2 MB). Engine: HEAD of `kavopdf/app`, built with `tools/p2w-bench/pod-prep.sh` (JDK 17 +
PDFBox-Android 2.0.27.0), converted with `ConvertOne` (the same `PdfToWord.Result` writes both the `.docx`
and the `.txt`). Nothing in the repo was modified, committed or pushed; nothing was uploaded to Drive.

---

## 1. Measured count and locations — 127, as expected, but not for the stated reason

**The premise needs one correction.** The open lead says the 127 are glyphs whose code "has no entry in the
page's /ToUnicode CMap". Measured: **every glyph in this document has a ToUnicode entry — 0 glyphs have no
entry.** What the 127 glyphs have is an entry whose *destination is U+FFFD*. The CMaps literally contain
`<0123> <FFFD>`, `<0124> <FFFD>`, `<0126> <FFFD>`, `<0127> <FFFD>`, and those four are the **only** U+FFFD
destinations in any of the document's four ToUnicode streams (117 = Effra-Regular, 102 = Effra-Bold,
93 = Effra-Medium; 78 = Webdings, which has none).

| measurement | value |
|:--|--:|
| glyphs walked on the 9 pages (texttrace) | **47,477** — matches the committed `t06` denominator exactly |
| glyphs with **no** ToUnicode entry | **0** |
| glyphs whose ToUnicode entry decodes to **U+FFFD** | **127** — the expected 127, no discrepancy |
| glyphs decoding to a Private-Use codepoint (U+F063, Webdings) | 2 — *not* part of the 127, see §2 |

The 127 are four CIDs on three Identity-H Type0 subsets (`CIDToGIDMap /Identity`, so CID = GID):

| CID | occurrences | fonts |
|:--|--:|:--|
| `0x0123` | 13 | REAQAG+Effra-Regular |
| `0x0124` | 89 | REAQAG+Effra-Regular 85, WWLUSW+Effra-Medium 2, IWIJEY+Effra-Bold 2 |
| `0x0126` | 23 | REAQAG+Effra-Regular 21, WWLUSW+Effra-Medium 2 |
| `0x0127` | 2 | REAQAG+Effra-Regular |

Locations by page (x/y in PDF user space, points, **origin bottom-left**; top-down y = 841.89 − y):

| page | count | CIDs | x range | y range |
|:--|--:|:--|:--|:--|
| 1 | 11 | 0x0123(ff) x3, 0x0124(fi) x4, 0x0126(ffi) x4 | 43.0–507.4 | 29.9–703.3 |
| 2 | 27 | 0x0123(ff) x2, 0x0124(fi) x17, 0x0126(ffi) x6, 0x0127(ffl) x2 | 28.1–523.6 | 47.1–801.1 |
| 3 | 12 | 0x0123(ff) x1, 0x0124(fi) x7, 0x0126(ffi) x4 | 43.0–535.9 | 124.0–784.7 |
| 4 | 5 | 0x0124(fi) x2, 0x0126(ffi) x3 | 43.0–391.1 | 162.7–729.9 |
| 5 | 29 | 0x0123(ff) x3, 0x0124(fi) x23, 0x0126(ffi) x3 | 59.2–644.9 | 19.7–794.0 |
| 6 | 12 | 0x0123(ff) x4, 0x0124(fi) x7, 0x0126(ffi) x1 | 38.5–526.9 | 173.1–784.2 |
| 7 | 14 | 0x0124(fi) x14 | 62.5–622.5 | 46.3–752.3 |
| 8 | 11 | 0x0124(fi) x9, 0x0126(ffi) x2 | 73.5–624.6 | 49.8–790.8 |
| 9 | 6 | 0x0124(fi) x6 | 72.0–404.8 | 256.5–649.7 |

Two independent instruments agree on the count: `page.get_texttrace()` (127 chars with codepoint U+FFFD) and
a content-stream re-parse of the raw CIDs (127 glyphs whose CID maps to U+FFFD). The per-code split
13/89/23/2 is identical in both. Full per-glyph coordinate list: appendix.

---

## 2. What the glyphs look like — four clusters, all four are **real text**

Rendered with `page.get_pixmap(clip=…)` at 500 dpi, one crop per CID plus a context crop
(files delivered alongside this report: `T06-crop-ff.png`, `T06-crop-fi-context.png`, `T06-crop-ffi.png`,
`T06-crop-ffl.png`, `T06-checkbox.png`).

| CID | picture verdict | the crop shows |
|:--|:--|:--|
| `0x0124` (89) | **`fi` ligature** — real text, not decoration | "mandatory.**Please fi ll** up in BLOCK letters only" — a single fused glyph with one dot, in the middle of the word *fill* |
| `0x0123` (13) | **`ff` ligature** — real text | "STD Tel. (**Off**):" — the two f's fused into one glyph, inside the word *Off* |
| `0x0126` (23) | **`ffi` ligature** — real text | "Bank/Branch to a**ffi**x rubber stamp of" — fused f-f-i with the dot carried over the i |
| `0x0127` (2) | **`ffl` ligature** — real text | "☐ **Offline**" — fused f-f-l, right after the e-KYC / Offline checkbox |

**None of the 127 is a bullet, a rule, a tick box, a rupee sign, a logo or a stamp.** They are typographic
ligatures of Latin letters inside ordinary English words.

The one glyph in this document that *is* decorative is **not** among the 127: the two `U+F063` Webdings
characters on page 2 ("☐ e-KYC ☐ Offline") draw an empty square — a checkbox drawn from a dingbat font.
It decodes to a Private-Use codepoint, so it never becomes U+FFFD; it is a separate, smaller defect
(the `.docx` carries it as a literal U+F063, which Word and Google render as tofu).

---

## 3. The answer: yes — the `.docx` could carry something strictly better

**What the `.docx` carries now:** U+FFFD, **141 times** (measured in `word/document.xml`).
Not 127 — see §4 for the exact reconciliation. It carries no letters for any of the 127 positions.
The `.txt` carries 127.

**What it should carry:** the component letters — `ff`, `fi`, `ffi`, `ffl` — as ordinary ASCII. Not the
Unicode presentation forms U+FB00/U+FB01/U+FB03/U+FB04: those would still not match the source's own words
in a text-recall or search comparison, and the source's intent is plainly the two or three letters.

**How I know which character each CID must be** (in the order the task asked for the evidence):

1. **The `/ToUnicode` CMap** is the thing that is broken, not the thing that names them — it says
   `<0123> <FFFD>` and nothing else. It gives the *set* of four, not the values.
2. **The encoding / CID identity**: all three faces are Type0 with `/Encoding /Identity-H` and
   `/CIDToGIDMap /Identity`, so the byte code in the content stream *is* the CID *is* the GID.
   Decoding the neighbouring CIDs through the same (otherwise complete) CMap yields ordinary words with a
   one-glyph hole exactly where the ligature sits: `Please 0x0124 ll up` → *fill*, `to a 0x0126 x` → *affix*,
   `Sta 0x0123` → *Staff*, `O 0x0127 ine` → *Offline*, `O 0x0126 ce` → *Office*, `O 0x0123 :` → *Off*.
3. **There is no glyph name to read, and I checked rather than assumed.** The embedded subset carries only
   `OS/2, cvt, fpgm, glyf, head, hhea, hmtx, loca, maxp, name, prep` — **no `post`, no `cmap`, no `GSUB`**.
   So the font offers no `/Differences` array and no glyph name; `fontTools` reports `glyph00291`…
   `glyph00295` because there is no post table at all. This is why the identification has to rest on
   context + metrics + the render, and why a fix cannot be read out of the font file.
4. **Advances agree with a fused ligature.** From `hmtx`: `f`=330, `i`=222, `l`=212; `ff`=637 (f+f=660),
   `fi`=539 (552), `ffi`=847 (882), `ffl`=858 (872). Each ligature is a little *narrower* than the sum of
   its components — the signature of fused glyphs, and each value sits in the right ratio band.
5. **The render** (§2) shows the joined shapes directly.

**Where the fix belongs.** Not in the `.docx` file after the fact: `ConvertOne` writes the `.docx` and the
`.txt` from one `PdfToWord.Result`, so the character mapping belongs in the text-extraction layer, where one
change corrects both outputs and the `t06` check for both. A per-(subset basefont, CID) override that fires
**only** when the CMap destination is U+FFFD is safe — it cannot touch a glyph that already decodes — and
this document needs exactly four entries: Regular 0x0123=ff, 0x0124=fi, 0x0126=ffi, 0x0127=ffl; Medium
0x0124=fi, 0x0126=ffi; Bold 0x0124=fi.

**A caveat on "the character"**: the PDF genuinely does not state it. The reader is currently inventing one
— MuPDF falls back to `chr(CID)`, which is why `page.get_text()` returns `Ĥ`/`Ħ`/`ģ`/`ħ` (U+0124, U+0126,
U+0123, U+0127) — literally the CID value as a codepoint. PDFBox, and therefore the engine, writes U+FFFD.
Both are wrong; neither is "the character", and any fix is an *inference* backed by the five lines of
evidence above, not a decode.

---

## 4. What the `.docx` carries, exactly — 141, and 14 of them are duplicates

Measured on `word/document.xml` of the `.docx` this tree produces (`pages=9, paragraphs=480`):

| where | U+FFFD |
|:--|--:|
| body flow (`w:t` outside `w:txbxContent`) | 126 |
| 15 positioned textboxes (`w:txbxContent`) | 15 |
| **total in the `.docx`** | **141** |

Per-page, body flow vs the source's per-page count:

| page | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| source PDF | 11 | 27 | 12 | 5 | 29 | 12 | 14 | 11 | 6 |
| `.docx` body flow | 11 | 27 | **2** | **4** | 29 | 12 | **28** | 11 | **2** |

The arithmetic closes: 127 − 15 (moved out of flow into textboxes on pages 3, 4 and 9: 10 + 1 + 4) + 14
(page 7 emits its 14 twice) = **126** in flow; plus the 15 textbox copies = **141**. So the `.docx`
carries every one of the 127 source positions, and carries 14 of them twice — that duplication is the
already-tracked line-placement/`t09`-`t12` defect, not extra undecodable glyphs.

---

## 5. The `.txt` side — the same gap, not a different one

* Committed store: the `.txt` texts themselves are not in the repo. What is committed is the scoreboard —
  `tools/p2w-bench/RANKING-TXT.csv`, line 5:
  `041122-Account_Opening_Form,11,4,7,1,t02_position t03_symbols t06_encoding t07_symbol_counts t08_line_order t09_page_furniture t12_word_invention`
  — `t06_encoding` **fails** for this document, and `FINDINGS/` records the pair as `t06 47477/127`.
* Re-measured on HEAD: the `.txt` this tree writes contains **127** U+FFFD and no BOM.
* `t06`'s pass condition is `fffd == 0`, and its first column is glyphs walked (47,477). So the `.txt`
  carries **exactly the same 127**, one per source ligature — **the same gap, same count, same cause**.
  It is not a different defect and it is not a writer fault: the `.txt` faithfully writes the U+FFFD that
  the extraction layer produced.
* The `.docx` half is therefore **worse than the `.txt` half by 14 occurrences** (141 vs 127), all of them
  duplicates, none of them new characters.

---

## 6. One-line recommendation for the next fixer run

**Add a font-scoped ligature override in the extraction layer (not the writer) that maps Effra CIDs
0x0123/0x0124/0x0126/0x0127 → `ff`/`fi`/`ffi`/`ffl` only when the ToUnicode destination is U+FFFD; it
should take `041122-Account_Opening_Form` from `t06 47477/127` to `47477/0` and the `.docx` from 141 U+FFFD
to 0, and it must be gated on a corpus run because the same four CIDs will recur in every Effra-typeset PDF.**

---

## Appendix — all 127 glyphs (page, x, y, CID, ligature, font)

1. p1 x166.1 y703.3 0x0124 fi Effra-Regular
2. p1 x507.4 y701.0 0x0126 ffi Effra-Regular
3. p1 x43.0 y695.3 0x0126 ffi Effra-Regular
4. p1 x355.9 y641.0 0x0123 ff Effra-Regular
5. p1 x357.0 y197.4 0x0123 ff Effra-Regular
6. p1 x85.0 y182.7 0x0124 fi Effra-Regular
7. p1 x446.9 y146.7 0x0124 fi Effra-Regular
8. p1 x86.4 y109.3 0x0126 ffi Effra-Regular
9. p1 x329.4 y109.3 0x0126 ffi Effra-Regular
10. p1 x388.2 y96.6 0x0124 fi Effra-Regular
11. p1 x58.6 y29.9 0x0123 ff Effra-Regular
12. p2 x145.5 y801.1 0x0126 ffi Effra-Medium
13. p2 x441.6 y785.0 0x0124 fi Effra-Regular
14. p2 x523.6 y785.0 0x0127 ffl Effra-Regular
15. p2 x79.0 y737.8 0x0124 fi Effra-Regular
16. p2 x319.9 y633.5 0x0126 ffi Effra-Regular
17. p2 x377.3 y633.5 0x0124 fi Effra-Regular
18. p2 x319.9 y520.1 0x0126 ffi Effra-Regular
19. p2 x377.3 y520.1 0x0124 fi Effra-Regular
20. p2 x65.5 y427.0 0x0126 ffi Effra-Medium
21. p2 x43.7 y384.0 0x0124 fi Effra-Regular
22. p2 x388.7 y384.0 0x0126 ffi Effra-Regular
23. p2 x226.7 y374.4 0x0124 fi Effra-Regular
24. p2 x349.7 y374.4 0x0123 ff Effra-Regular
25. p2 x316.1 y309.9 0x0124 fi Effra-Regular
26. p2 x349.2 y288.5 0x0124 fi Effra-Regular
27. p2 x457.5 y162.8 0x0124 fi Effra-Medium
28. p2 x64.0 y149.0 0x0124 fi Effra-Regular
29. p2 x298.1 y149.0 0x0124 fi Effra-Regular
30. p2 x52.0 y139.8 0x0124 fi Effra-Regular
31. p2 x73.0 y130.6 0x0124 fi Effra-Regular
32. p2 x145.1 y130.6 0x0127 ffl Effra-Regular
33. p2 x52.0 y121.4 0x0124 fi Effra-Regular
34. p2 x181.1 y84.4 0x0123 ff Effra-Regular
35. p2 x109.0 y69.7 0x0124 fi Effra-Regular
36. p2 x67.0 y60.9 0x0124 fi Effra-Regular
37. p2 x244.1 y60.9 0x0124 fi Effra-Regular
38. p2 x28.1 y47.1 0x0126 ffi Effra-Regular
39. p3 x310.6 y784.7 0x0124 fi Effra-Regular
40. p3 x43.0 y767.6 0x0126 ffi Effra-Regular
41. p3 x512.3 y739.7 0x0126 ffi Effra-Regular
42. p3 x371.7 y674.0 0x0124 fi Effra-Regular
43. p3 x464.4 y674.0 0x0124 fi Effra-Regular
44. p3 x535.9 y367.6 0x0124 fi Effra-Regular
45. p3 x465.7 y303.4 0x0126 ffi Effra-Regular
46. p3 x535.3 y300.1 0x0126 ffi Effra-Regular
47. p3 x241.6 y243.8 0x0123 ff Effra-Regular
48. p3 x292.9 y136.7 0x0124 fi Effra-Regular
49. p3 x368.1 y136.7 0x0124 fi Effra-Regular
50. p3 x211.6 y124.0 0x0124 fi Effra-Regular
51. p4 x137.5 y729.9 0x0124 fi Effra-Medium
52. p4 x391.1 y656.6 0x0126 ffi Effra-Regular
53. p4 x89.2 y432.1 0x0124 fi Effra-Regular
54. p4 x205.1 y382.7 0x0126 ffi Effra-Regular
55. p4 x43.0 y162.7 0x0126 ffi Effra-Regular
56. p5 x59.2 y794.0 0x0126 ffi Effra-Regular
57. p5 x488.0 y794.0 0x0123 ff Effra-Regular
58. p5 x477.1 y785.0 0x0124 fi Effra-Regular
59. p5 x148.9 y776.0 0x0124 fi Effra-Regular
60. p5 x629.8 y776.0 0x0124 fi Effra-Regular
61. p5 x202.8 y758.0 0x0124 fi Effra-Regular
62. p5 x562.7 y722.0 0x0124 fi Effra-Regular
63. p5 x421.5 y704.0 0x0124 fi Effra-Regular
64. p5 x167.9 y695.0 0x0124 fi Effra-Regular
65. p5 x340.1 y695.0 0x0124 fi Effra-Regular
66. p5 x65.7 y686.0 0x0124 fi Effra-Regular
67. p5 x202.1 y659.0 0x0124 fi Effra-Regular
68. p5 x473.4 y623.0 0x0124 fi Effra-Regular
69. p5 x644.9 y623.0 0x0124 fi Effra-Regular
70. p5 x538.4 y614.0 0x0124 fi Effra-Regular
71. p5 x183.3 y551.0 0x0123 ff Effra-Regular
72. p5 x300.7 y524.0 0x0124 fi Effra-Regular
73. p5 x644.8 y524.0 0x0124 fi Effra-Regular
74. p5 x522.9 y515.0 0x0124 fi Effra-Regular
75. p5 x132.1 y506.0 0x0124 fi Effra-Regular
76. p5 x474.0 y497.0 0x0124 fi Effra-Regular
77. p5 x393.7 y415.9 0x0124 fi Effra-Regular
78. p5 x382.4 y325.9 0x0123 ff Effra-Regular
79. p5 x65.7 y316.9 0x0124 fi Effra-Regular
80. p5 x260.7 y280.9 0x0124 fi Effra-Regular
81. p5 x498.3 y199.9 0x0126 ffi Effra-Regular
82. p5 x614.1 y199.9 0x0124 fi Effra-Regular
83. p5 x71.0 y181.9 0x0124 fi Effra-Regular
84. p5 x483.4 y19.7 0x0126 ffi Effra-Regular
85. p6 x71.2 y784.2 0x0124 fi Effra-Regular
86. p6 x38.5 y737.9 0x0124 fi Effra-Regular
87. p6 x464.5 y673.1 0x0124 fi Effra-Regular
88. p6 x526.9 y608.3 0x0123 ff Effra-Regular
89. p6 x105.2 y552.7 0x0124 fi Effra-Regular
90. p6 x478.3 y450.9 0x0123 ff Effra-Regular
91. p6 x278.7 y321.2 0x0126 ffi Effra-Regular
92. p6 x338.0 y293.5 0x0124 fi Effra-Regular
93. p6 x172.4 y265.7 0x0123 ff Effra-Regular
94. p6 x103.5 y228.6 0x0124 fi Effra-Regular
95. p6 x223.8 y228.6 0x0123 ff Effra-Regular
96. p6 x461.0 y173.1 0x0124 fi Effra-Regular
97. p7 x181.3 y752.3 0x0124 fi Effra-Regular
98. p7 x471.3 y752.3 0x0124 fi Effra-Regular
99. p7 x424.9 y740.3 0x0124 fi Effra-Regular
100. p7 x141.8 y389.3 0x0124 fi Effra-Regular
101. p7 x136.2 y377.3 0x0124 fi Effra-Regular
102. p7 x371.4 y335.8 0x0124 fi Effra-Regular
103. p7 x367.4 y294.3 0x0124 fi Effra-Regular
104. p7 x291.4 y266.3 0x0124 fi Effra-Bold
105. p7 x417.3 y214.3 0x0124 fi Effra-Regular
106. p7 x62.5 y186.3 0x0124 fi Effra-Regular
107. p7 x342.9 y114.3 0x0124 fi Effra-Regular
108. p7 x386.6 y102.3 0x0124 fi Effra-Regular
109. p7 x131.6 y74.3 0x0124 fi Effra-Regular
110. p7 x622.5 y46.3 0x0124 fi Effra-Regular
111. p8 x624.6 y790.8 0x0124 fi Effra-Regular
112. p8 x120.6 y713.8 0x0126 ffi Effra-Regular
113. p8 x180.6 y589.8 0x0124 fi Effra-Regular
114. p8 x90.1 y573.8 0x0124 fi Effra-Regular
115. p8 x112.8 y549.8 0x0126 ffi Effra-Regular
116. p8 x90.1 y533.8 0x0124 fi Effra-Regular
117. p8 x240.8 y249.8 0x0124 fi Effra-Regular
118. p8 x532.6 y221.8 0x0124 fi Effra-Bold
119. p8 x215.8 y193.8 0x0124 fi Effra-Regular
120. p8 x282.6 y76.8 0x0124 fi Effra-Regular
121. p8 x73.5 y49.8 0x0124 fi Effra-Regular
122. p9 x72.0 y649.7 0x0124 fi Effra-Regular
123. p9 x172.7 y516.9 0x0124 fi Effra-Regular
124. p9 x79.0 y498.2 0x0124 fi Effra-Regular
125. p9 x72.0 y387.9 0x0124 fi Effra-Regular
126. p9 x219.7 y256.5 0x0124 fi Effra-Regular
127. p9 x404.8 y256.5 0x0124 fi Effra-Regular

---

### Method and limits

* Counts from `page.get_texttrace()` (MuPDF 1.28.6 via PyMuPDF) cross-checked against a hand-written
  content-stream parse (Tf/Tj/TJ/Tm with CTM tracking) that reads the raw 2-byte CIDs.
* Coordinates are from the content-stream parse; y is PDF user space (origin bottom-left). Cross-checked
  against MuPDF's own char bbox for the first glyph on page 1: x 54.1 vs 58.6 (string origin vs glyph
  origin), y 808.2–814.2 = 841.89 − 29.9 ✓.
* `.docx`/`.txt` produced with the repo's own `ConvertOne` on a tree built by `pod-prep.sh`; no repo file
  was modified, no commit, no push, no Drive upload.
* Not measured: the fillable twin's extra 4 missing characters. Its PDF carries the *same* 127 ligature
  glyphs (same 13/89/23/2 split) but `RANKING.csv` scores it at 131 missing, so 4 of its missing characters
  come from something other than this ligature set — that is a separate measurement, not done here.
