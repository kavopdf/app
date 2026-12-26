# 26 DEC — `defect-group-big:encoding` attempt 2/10: the glyph an `/ActualText` substitution swallowed is INSERTED from a content-order walk — LANDED, `.txt` clean 240 → 241

**Run:** fixer, 26 Dec 12:0x IST slot · **Row:** `defect-group-big:encoding`, frozen · **Outcome: kept (LANDED)**
**Stage:** B — Google refused **0 of 244**, LibreOffice refused **0 of 244**; snapshot **11 of 68 frozen rows still open** before this attempt.

## The lever (named by a read-only sub-agent this run)

`FINDINGS/defect-group-big:encoding-24DEC-SCRIPT-TELUGU-03-T12-IS-A-CENSUS-GAP-24DEC-fixer.md`
(attempt 1, reverted) said the source census is one character short on `script-telugu-03` and that
the next attempt must build the census from `get_texttrace()` + `/ActualText` in content order,
never keyed by `Tm` x (attempt 1's failure).

The sub-agent measured the correction: the declaration is already IN the census — MuPDF applies it
and then its dedupe drops one of two characters that collide at x 267.49/267.5. So the census has
to **gain** a character the declared page does not contain, and only the trace has it (gid 40, a
real advance). The fix is an **insertion rule** in `verify_txt.glyph_truth`, not a rebuild: a
trace-driven census moved 7 of the 8 `/ActualText` documents (devanagari 1083→1037, tamil
944→888) for no verdict gain, and was rejected on that measurement.

## The change — `tools/p2w-bench/verify_txt.py` only (no engine change, no new file)

* three helpers above `glyph_truth`:
  * `_content_ops(data)` — a tokenizer for `Tf / Tj / TJ / ' / " / BDC / BMC / EMC` (and the
    strings, arrays, dicts they carry), in content order;
  * `_actualtext_groups(doc, pg, trace)` — walks the page content stream, pushes the decoded
    `/ActualText` (utf-16-be) at each `BDC`, records `(first_ordinal, end_ordinal, text)` at
    `EMC`, counting glyph ordinals from the show operators with the font's own code width
    (`/Type0` = 2 bytes). Returns `None` unless the content-stream code count equals the trace's
    `gid != -1` count (740 on telugu-03 page 1 — equal);
  * `_trace_code_text(trace, groups)` — ordinal → text, the declaration applied **once per
    group** (a two-glyph group gets `""` for its second glyph; repeating it produced 1132 chars
    instead of 1001 in the sub-agent's measurement).
* **rule (4)** inside `glyph_truth`, after the rule 1–3 `try/except` and before the widget block:
  diff `walked` against the trace text on the **nonspace** sequences, insert only the surplus
  characters that a declaration itself supplies, right to left, counting
  `stats["actualtext_glyphs"]`. New `stats` key `actualtext_glyphs: 0`.

Three gates bound the blast radius: 232 of 244 documents have no `/ActualText` in
`pg.read_contents()` and return at the first gate; the ordinal check no-ops any page whose code
count and trace count disagree; only a character a declaration itself supplies can ever be added.

## Measured — before / after, all 244 `.txt`

`python3 tools/p2w-bench/restamp_txt.py --run` (244 scored in 14 s) then `--report`:

| | HEAD (engine `42ec78fe9ea2afef`) | with the change |
|---|---:|---:|
| `.txt` scored | 244 | 244 |
| `.txt` clean | **240** | **241** |
| newly clean | — | **script-telugu-03** (no longer fails `t12_word_invention`) |
| newly failing | — | **0** |
| unchanged | — | 243 |

On the target: census 1028 → 1029 chars, the word `పిల్ల` → `పిల్లల`; `t07_symbol_counts`
869 → 870 (still pass); 10 of 12 checks identical; the document reads 9/12 applicable, 9 passed,
3 abstained — **PASS**.

`restamp_txt.py --apply` wrote `RANKING-TXT.csv` (244 rows) and `STATE-TXT.json`
(engine `76e3ff3287cf8cef`): **241 of 244 clean (98.8%)**.

## Gates

    python3 tools/p2w-bench/regress.py --check   -> PASS (docx no document worse; txt no document worse than baseline; google-safe PASS)
    bash tools/p2w-bench/txt-gate/regress-txt-gate.sh -> GATE: PASS (244 compared, 0 worse; 1 improved: 400_comic_page_speech_bubbles rows 14 -> 15)

## Why it lands where attempt 1 did not

Attempt 1 keyed the declaration by `Tm` x and mangled the census (1028 → 1037, word `పిల్లూడా`,
`t12` still 1 invented). This attempt keys it by **glyph ordinal in content order** — the count
check makes a wrong ordinal assumption a no-op rather than a wrong answer — and inserts only what
a declaration supplies. The `t12` failure is gone and no document got worse.
