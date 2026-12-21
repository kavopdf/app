# The font-size gate moves 2 of 244 documents, not 7 — and the five Indic-script documents are untouched

**22 Dec 2026, second agent of the relay slot.** Written from the agent's own measurement; the numbers below
are its before/after `word/document.xml` hashes (`hash_before.json` / `hash_after.json`, 244 keys each, kept
in the run's sandbox) and its `gverify.py --lo` / `probe-docx.sh` runs.

## The count

HEAD engine `bd92cc904b0c3beb` converted the whole corpus (`corpus-convert.py --force -j 4`), sha256 of
`word/document.xml` taken for all 244. The gate (`sizePt >= 2 * size` in `runsOf()`) applied, engine rebuilt
(`4ee534112ca86b36`), corpus converted again, hashes taken again.

**2 documents differ: `041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled`.**

An earlier count of 7 in the relay's own finding included five Indic-script documents; that count came from a
baseline hash file that still carried five documents from an intermediate build. It is withdrawn. This is the
controlled measurement.

## The five, before and after

| document | LibreOffice | Google | verdict |
|:--|:--|:--|:--|
| `40_devanagari_shaping_font` | 42/47 → 42/47 | 43/47 → 43/47 | UNCHANGED |
| `script-bengali-02` | 40/42 → 40/42 | 36/42 → 36/42 | UNCHANGED |
| `script-devanagari-heavy-08` | 44/47 → 44/47 | 40/47 → 40/47 | UNCHANGED |
| `script-malayalam-06` | 39/42 → 39/42 | 37/42 → 37/42 | UNCHANGED |
| `script-tamil-01` | 39/47 → 39/47 | 40/47 → 40/47 | UNCHANGED |

Zero checks gained, zero lost, on either renderer; the failing sets are identical. `probe-docx.sh` content-hashed
each one to the same 8 hex digits on both sides and reused the same Google Doc. `01_page_count` passes (1 vs 1)
in all five before and after, and `10_font_sizes` fails only in `script-devanagari-heavy-08` (source 5, render
3) identically on both sides. **No page-count refusal was created, because nothing on these five changed.**

## The two that do move

Gated `041122-Account_Opening_Form`: **Google 25/47 with `01_page_count` source 9 render 10**, and `10_font_sizes`
failing 10 against 6; LibreOffice 28 passed. HEAD scores it 26/47 with `01_page_count` passing. So the gate does
not merely fail to help the primary renderer — it creates the refusal there, which is why the relay's patch was
not landed. Gated `Account_Opening_Form_Fillable_filled`: Google 21/47, LibreOffice 23 passed.

The agent did not leave its engine change reverted in its own sandbox (it ran out of its time budget), and it did
not write its `INDIC-GATE-MEASUREMENT.md`. Both are recorded here rather than silently dropped; the relay's tree
is clean and its engine is `bd92cc904b0c3beb`.
