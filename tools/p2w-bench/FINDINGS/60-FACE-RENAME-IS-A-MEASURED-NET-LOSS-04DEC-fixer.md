# 60_text_column_right_edge: the DejaVu Serif -> Verdana rename is a measured NET LOSS in Google

**04 Dec 2026, fixer run 17:54 IST.** This closes the standing `60` lead by measurement, so no run
spends a slot on it again.

## The lead that was carried in

`FIXER-BRIEF.md` and the previous run's handoff recorded: Google has no DejaVu Serif and substitutes
Arial, which is 1.151x narrower (fontTools), so lines end short and `60_text_column_right_edge` fails on
58 documents. Renaming the declared family to Verdana was measured in Google to move `313` from 82.66 %
to 94.32 % share@5px and `321` from 83.18 % to 95.17 %. It was not committed for two stated reasons:
it was believed to cost `53_embedded_faces`, and this pod has no Verdana.

## Both objections were tested this run

**Objection (b), the proxy, is answerable and was answered.** A fontconfig alias
`<alias binding="same">Verdana -> DejaVu Serif</alias>` makes `fc-match Verdana` resolve to
`DejaVuSerif.ttf` (0.1 % of Verdana's advance sum on a 73-character probe), and a `.docx` declaring
`Verdana` then renders in LibreOffice with geometry identical to the same file declaring `DejaVuSerif`
(3 lines, max x1 = 561.95 pt both). Without the alias it falls back to Noto Sans and reflows to 2 lines.
So the proxy objection is a five-minute configuration, not a blocker. It is also worth noting what it
buys: it makes the proxy agree with the old render, so LibreOffice can no longer discriminate the two
arms at all.

**Objection (a) is not answerable, and it is the one that decides.** `53_embedded_faces`
(`tools/p2w-bench/verify_google.py:2218-2285`) is not a Google check — it reads the `.docx` and charges
the **declared name**. Its own comment at `:2231` says so: *"The .docx side is NOT grouped — a name is
taken for what it says."* Leaving the embedded font parts untouched is irrelevant; 53 never reads
`fontTable.xml` or the font binaries. Declaring `Verdana` makes `d_fa["dejavuserif"] = 0`, ratio
`0.000 < SHARE_FLOOR 0.25`, and the family is reported lost by construction.

## The measured outcome

Across the 12 documents the previous run measured: **0 gain a check, 7 lose one.** `313` goes from
41/42 failing `60` to 41/42 failing `53`. Two documents that were 42/42 clean drop to 41/42. And three
of the seven losses (`304`, `361`, `390`) are on Google exports that are **pixel-identical before and
after** — the loss is the name comparison, not the drawing. No whole-document face swap (Verdana, Libre
Baskerville) ever does better than 41/42 or 46/47.

## Verdict

The rename buys share@5px and buys **zero passed checks**, while costing two documents their clean
verdict. It is a measured net loss in the truth renderer. Do not re-propose it.

`60_text_column_right_edge` is therefore **the face Google substitutes, and there is no engine string
that fixes it** — the source's own face (DejaVu Serif) is precisely the face Google will not draw, and
`53` charges the name. The only remaining route is an instrument question, not an engine one: whether
`53`'s `.docx` side should be bucketed by reader-family the way its source side already is. That is a
policy decision and is recorded here rather than taken.

Patch kept for the record: `PATCHES/FACE-RENAME-DEJAVUSERIF-TO-VERDANA-REFUTED-04DEC.patch`
(verified with `git apply --check`, exit 0, never committed).
