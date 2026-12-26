# `defect-group-big:encoding` — is the /ActualText census rewrite one change to `tools/p2w-bench/verify_txt.py`?

**Answer: YES — but not the rewrite the finding asks for.**

It is implementable as **one change in one file**, with **no engine change, no new file, and no
change to the 244-document `.txt` verdicts except the one document the row is about**. What lands
is *not* "build the census from `get_texttrace()`": that is a rebuild, it moves the census of 7 of
the 8 `/ActualText` documents that are in the tree, and it is unnecessary. What lands is a fourth
rule inside `glyph_truth` that **inserts the one glyph the `/ActualText` substitution swallowed**,
built from a content-order walk of the page's `/ActualText` groups over the trace's glyph
ordinals.

Everything below is measured on the tree at `38c46f9` (26 Dec) with PyMuPDF 2.3 / MuPDF 1.28.7,
read-only: the repo was cloned, nothing in it was edited, nothing was committed.

Reproduce the starting point:

    python3 tools/p2w-bench/verify_txt.py benchmarks/corpus-extra/script-telugu-03.pdf \
        tools/engine-verify/--help/script-telugu-03.txt
    -> t12_word_invention  source=1028  txt=1   FAIL

---

## 0. What is actually missing (this corrects the finding's own diagnosis)

The finding says "the census loses it: PyMuPDF's substitution". The substitution is *in* the census.
The characters that are missing are one that the substitution caused MuPDF's own dedupe to drop.

Page 1 content stream, at `పిల్లల`:

    /Span<</ActualText<FEFF0C4D0C32>>>          % "్ల"
    BDC
    1 0 0 1 266.8 520.689 Tm /F1 11 Tf <51> Tj   % code 81, no /ToUnicode entry
    EMC
    1 0 0 1 267.5 520.689 Tm /F1 11 Tf [<1B05>…] TJ   % 1B = ల, gid 40, real advance 7.8pt

Measured on that page:

| source | characters at the word | length |
|---|---|---|
| `get_texttrace()` | `ప ి ల` (span 89) · `Q` = code 0x51 at 266.8, bbox width **0** (span 90) · `ల` gid 40 at 267.5, width **7.8** (span 91) | 6 |
| `get_text()` / `rawdict` | `ప ి ల ్ ల` — the declaration's `్ల` at 267.49 with width 0, and **no** glyph at 267.5 | 5 |
| `glyph_truth()` (census) | same 5 characters as `get_text()` | 1028 total |
| the `.txt` | `ప ి ల ్ ల ల` | 6 |

So: MuPDF applies the declaration (its two characters are in the text layer), then places them at
267.49, where they collide with the real `ల` at 267.5; PyMuPDF's dedupe keeps one of the two. That
is the same phenomenon `glyph_truth` rules 1–3 already exist for, one level upstream.

Consequences for the fix:

* adding the declaration's text to the census is **wrong** — it is already there. Adding it makes
  1030 and still leaves `t12` failing on the word;
* the census has to **gain a character the declaration page does not contain**. Only the trace has
  it. Hence a trace-driven *insertion*, not a trace-driven *census*.

The trace's own characters at that word, with the declaration applied per glyph, are exactly the
`.txt`'s: over the whole document `Counter(trace text) - Counter(txt text)` is **empty** and
`Counter(txt) - Counter(trace)` is **empty** (nonspace). That is the proof the target is reachable.

---

## 1. Can `glyph_truth` be fed from `get_texttrace()` without breaking rules 1–3 and the 244-doc census?

Three separate questions; the answers differ.

**(a) The span walk already reads the trace.** `glyph_truth` has built every span's characters from
`trace = pg.get_texttrace()` (line 1205) since long before this row — the span loop at line 1440
takes `stext = "".join(chr(c[0]) …)` from `span["chars"]` and splices it into the page's declared
text (`declared_page`, line 1221). What it does **not** do is read the glyph *ordinal*, and it
treats a span whose text cannot be located in `declared_page` as contributing nothing
(lines 1498–1501: `if idx < 0: stats["declared"] += len(chars); continue`). Span 90 is that case:
its text is `Q`, `Q` is not in the declared page, so it is skipped — and the page's declared text is
one character short anyway.

**(b) Rules 1–3 are untouched by any of this.** They read `_recs`, built from
`pg.get_text("rawdict")` at line 1556, not from the trace and not from `walked` — except rule 3,
which compares `Counter(walked)` against `Counter(rawdict chars)`. Two consequences:

* an insertion placed **after** rule 3 (which is where the patch goes) can never be mistaken for a
  text-mode duplicate and never enters `dup_chars`;
* a *rebuild* of `walked` does change rule 3's `dup_chars` census, because rule 3 is a function of
  `walked`. On script-telugu-03 today `dup_chars = {'ూ': 5, 'ా': 5, 'త': 1, 'క': 1, 'న': 1}`; a
  trace rebuild removes the 5 `ా` and 5 `ూ` from `walked`, so rule 3 stops counting them. The net
  t01 arithmetic happens to survive (the subtraction becomes a no-op), but the census that t01
  subtracts from is no longer the one that was measured for 244 documents.

**(c) A census rebuilt from the trace is measured and is NOT safe to land.** I built it: content-order
trace text with the declarations applied per glyph, newlines from the span `y` changes. On
script-telugu-03 it reads `పిల్లల` correctly and passes (`t12` 0 invented, `t01` 100.0), but:

| document | census now | census rebuilt |
|---|---|---|
| script-bengali-02 | 876 | 890 |
| script-kannada-05 | 1185 | 1160 |
| script-devanagari-heavy-08 | 1083 | **1037** |
| script-telugu-03 | 1028 | 1044 |
| script-tamil-01 | 944 | **888** |
| script-malayalam-06 | 941 | 938 |
| script-gujarati-04 | 678 | 678 |
| script-mixed-indian-07 | 926 | 908 |

7 of the 8 `/ActualText` documents move, by up to 56 characters, and the word multiset moves with
them (script-telugu-03: 30 source words lost / 15 extra against its `.txt`, versus 11 / 10 today —
t01 absorbs it only because its zero-character-deficit cap fires). That is a rewrite of the
instrument for every marked-up document, and it has to be re-verified on the 4 `/ActualText`
documents that are not in the tree. It buys nothing the insertion does not.

**So: the trace can be *added to* `glyph_truth` freely; it cannot *replace* `declared_page` as the
skeleton without moving 7 documents' census.** `declared_page` is the layout (newlines, spaces,
reading order); the trace is the characters. That division is the whole reason the existing code
looks the way it does, and the patch keeps it.

---

## 2. Exactly what changes

One file: `tools/p2w-bench/verify_txt.py`. Two new module-level helpers, one new block inside
`glyph_truth`, one new `stats` key. No other file, no signature change, no change to `compare()`,
`_src_text()`, `_src_runs()` or any check id.

### 2.1 Insert two helpers immediately above `def glyph_truth(path)` (line 1128)

```python
_CS_WS = " \t\r\n\f\x00"
_CS_DELIM = "()<>[]{}/%"

def _content_ops(data):
    """(operator, operands) of a content stream, in content order.
    Enough of PDF 32000-1 7.2 for Tf / Tj / TJ / ' / " / BDC / BMC / EMC.
    A string operand is bytes - the codes as drawn."""

def _actualtext_groups(doc, pg, trace):
    """[(first_glyph_ordinal, end_ordinal, declared_text)] in CONTENT order, or None.

    Ordinals count the page's glyphs in the order the content stream draws them.
    get_texttrace() reports one entry per glyph plus one extra entry per additional
    character a multi-character /ToUnicode mapping produced; the entries that START a
    glyph are the ones carrying a glyph id (>= 0).  MEASURED on all 8 /ActualText
    documents in benchmarks/corpus-extra: that count equals the content stream's code
    count exactly (757, 928, 871, 740, 810, 727, 584, 795 - all equal).
    Returns None if anything does not line up, and the caller then does nothing.
    """

def _trace_code_text(trace, groups):
    """(text, declared_chars): the page's characters from the trace with the
    declarations applied PER GLYPH (one declaration per group, not per glyph)."""
```

`_actualtext_groups` does, in order:

1. `raw = pg.read_contents()`; `if b"/ActualText" not in raw: return None`
   → **232 of the 244 documents return here** and are byte-identical.
2. code width per font: `two[name] = "/Type0" in doc.xref_object(font_xref)`
   (`doc.get_page_fonts(pg.number)`), so a show-op's code count is `len(s) // 2` or `len(s)`.
3. walk `_content_ops`; on `Tf` remember the font; on `Tj`/`TJ`/`'`/`"` add the code count to
   `ordinal`; on `BDC` push `(ordinal, /ActualText string decoded utf-16-be with the BOM
   stripped)`; on `BMC` push `(ordinal, None)`; on `EMC` pop and, if a declaration was open and
   `ordinal > start`, record `(start, ordinal, text)`.
4. `drawn = sum(1 for s in trace for c in s["chars"] if c[1] != -1)`;
   `if drawn != ordinal: return None`.

`_trace_code_text` maps ordinal → text: `at[first] = declared_text`, `at[k] = ""` for the rest of
the group's glyphs (so a two-glyph declaration contributes its text **once** — repeating it per
glyph is a measured bug: it produced 1132 characters instead of 1001), and for a glyph not in a
group, `chr(u)`. Trace entries with `gid == -1` are continuation characters of the previous glyph
and are dropped when that glyph is declared.

### 2.2 Insert rule 4 inside `glyph_truth`, between line 1660 and line 1661

That is: **after** the rule 1–3 `try/except` closes (line 1658–1660) and **before** the widget block
(line 1661, `# Widget appearance streams: …`). `walked` exists from line 1533; `trace` from 1205.

```python
            # (4) A GLYPH AN /ActualText SUBSTITUTION SWALLOWED IS STILL A DRAWN GLYPH.
            try:
                _groups = _actualtext_groups(d, pg, trace)
                if _groups:
                    _tt, _declared = _trace_code_text(trace, _groups)
                    _w_ns = [c for c in walked if not c.isspace()]
                    _t_ns = [c for c in _tt     if not c.isspace()]
                    if _t_ns != _w_ns:
                        import difflib
                        _wpos = [i for i, c in enumerate(walked) if not c.isspace()]
                        _sm = difflib.SequenceMatcher(None, _w_ns, _t_ns, autojunk=False)
                        _add = []
                        for _op, _i1, _i2, _j1, _j2 in _sm.get_opcodes():
                            if _op not in ("insert", "replace"):
                                continue
                            _extra = _t_ns[_j1 + (_i2 - _i1):_j2]     # only the surplus
                            if not _extra:
                                continue
                            if not all(c in _declared for c in _extra):   # GATE
                                continue
                            _at = (_wpos[_i1 - 1] + 1) if _i1 > 0 else 0
                            _add.append((_at, "".join(_extra)))
                        for _at, _txt in sorted(_add, reverse=True):   # right to left
                            walked = walked[:_at] + _txt + walked[_at:]
                            stats["actualtext_glyphs"] = \
                                stats.get("actualtext_glyphs", 0) + len(_txt)
            except Exception:
                pass
```

Add `"actualtext_glyphs": 0` to the `stats` dict at line 1141 so the counter is always present.

**What the three gates are, and why each is load-bearing**

| gate | effect | why |
|---|---|---|
| `b"/ActualText" not in read_contents()` | returns before any work | 232 / 244 documents untouched, and no cost on them |
| content-stream code count == trace glyph-id count | else `None`, no-op | the ordinals are only the same sequence if the counts agree; on a page with a Form XObject whose text is not in the page stream this fails and the document is left alone |
| only characters a declaration itself supplies may be inserted | a non-declared surplus can never be added | this arm can only add a character the page declares; it cannot invent one |

**Why an insertion and not the `idx < 0` branch.** The obvious place to patch is the miss branch at
lines 1499–1501 (that is where span 90 is dropped). Patching *there* does not work, and I measured
it: emitting the declared text at that point and advancing the cursor past the declared text in
`declared_page` (or not advancing) both leave the census at **1028** — because the character that is
missing is not in `declared_page` at all, so no splice of `declared_page` can restore it. The
skeleton has to be left alone and the character added afterwards.

### 2.3 Result on the target document (measured)

```
census 1028 -> 1029   (stats["actualtext_glyphs"] = 1)
word   పిల్ల -> పిల్లల
t07_symbol_counts  (869, 873, True, True) -> (870, 873, True, True)      still PASS
t12_word_invention (1028, 1, False, True) -> (1029, 0, True, True)       PASS
other 10 of 12 checks: identical
```

---

## 3. Pitfalls, with the numbers I measured

1. **The 989 declarations are not 989 problems.** The repo's own 24 Dec measurement puts
   `/ActualText` at 989 declarations in **12 of 244** documents (the finding says 988; the two
   counts differ by one declaration in `413_tagged_pdf_actualtext`). I re-counted the 8 of those 12
   that are in the tree — `benchmarks/corpus-extra/script-*.pdf` — and got **636**, matching the
   agent's per-document figures exactly (bengali-02 175, kannada-05 136, devanagari-heavy-08 108,
   telugu-03 57, tamil-01 46, malayalam-06 45, gujarati-04 40, mixed-indian-07 29). Of the 636,
   **exactly one** leaves the census short: telugu-03, by `ల` ×1. The other seven have
   `trace text − census = ∅`; their whole difference is the surplus rules 1–3 already census
   (`ా`×37 on kannada, `य`×26 / `ं`×12 on devanagari, `સ`×9 on gujarati, `ছ`×3 on bengali …).

2. **Multi-glyph declarations.** 2 of telugu-03's 57 groups cover two glyphs
   (`/Span<</ActualText<FEFF0C320C4D0C320C3F>>> BDC … [<5C>69<51>]TJ EMC`). The declaration's text
   replaces the **group**, not each glyph: mapping ordinal → text for every ordinal in the range
   produced a 1132-character trace text instead of 1001, and would have added 130 bogus characters.
   `_trace_code_text` writes `""` for `first+1 … end-1`.

3. **Trace entries are not one per glyph.** 1015 trace entries on telugu-03 page 1 against 740
   codes: 275 of them carry `gid == -1` and are the extra characters of a multi-character
   `/ToUnicode` mapping (e.g. code `0x02` → `0C4D 0C30`). Ordinals must count only the `gid >= 0`
   entries. This is an *undocumented* PyMuPDF property — measured to hold on all 8 documents, and
   the count check in gate 2 is what makes a wrong assumption harmless rather than wrong.

4. **Spaces.** The trace contains the space glyphs (`u = 0x20`, gid 7), and the alignment is done on
   the **nonspace** sequences on both sides, so a declared character that happens to be whitespace
   is never inserted (the diff cannot see it) — a deliberate under-claim, not a bug. Declarations
   that supply a ZWNJ (`\u200c`, present in this document's 57) are inserted like any other
   character.

5. **Rules 1–3 and their `dup_chars` are untouched**, but only because rule 4 runs after them. Put
   it before rule 3 and the inserted `ల` is counted as a text-mode surplus in `dup_chars`, which
   t01 then subtracts — the census gain would be silently cancelled in the t01 deficit.

6. **Performance.** `_content_ops` is a single pass over the content stream: 13 KB / 680 show-ops on
   telugu-03 costs **+15–25 ms** per `/ActualText` page (11 → 28 ms on bengali-02, 9 → 25 ms on
   telugu-03). The 232 documents without a declaration cost nothing (`bytes.find`). The largest
   content stream in the tree (Prakashan, 44 KB) has no `/ActualText` and is unchanged
   (0.897 s → 0.867 s, noise). `difflib.SequenceMatcher` on ~900 characters is sub-millisecond.
   Total over the 34 local PDFs: 1.32 s → 1.20 s.

7. **`read_contents()` can raise** on a broken or encrypted page — it is inside the `try`, and the
   `except Exception: pass` keeps today's behaviour.

8. **A `BDC … EMC` with no glyphs inside** (`ordinal == start`) is skipped; nested `BMC` inside a
   declared `BDC` pops correctly off a stack.

9. **`test_txt_checks.py` is 7/8 at HEAD** (case "rows glued onto one line fires only t04") — a
   pre-existing failure, and **still 7/8 with the patch**. No new test failure.

10. **Would `t12` actually pass on script-telugu-03?** Yes, measured, not argued: census 1029,
    `t12_word_invention = (1029, 0, True, True)`, the only other check that moves is
    `t07_symbol_counts` 869 → 870 (still pass), and 10 of 12 checks are byte-identical. The
    document goes from `8 passed, 3 abstained, FAIL` to `9 passed, 3 abstained, PASS` — 240 → 241
    clean, the target the finding sets.

---

## 4. Does any other of the 244 documents' census plausibly move?

**Measured on every PDF in the tree (34 documents, including all 8 that carry `/ActualText`):**

    census changed:  script-telugu-03  1028 -> 1029        (1 of 34)
    verdict changed: script-telugu-03  ['t12_word_invention'] -> []   (1 of 34)
    everything else: byte-identical census, byte-identical verdict

**Reasoned for the 244:**

* 232 of 244 have no `/ActualText` in any page's content stream and return at the first gate — the
  census is byte-identical by construction.
* 12 of 244 have declarations. 8 are measured above; **only 1 moves**. The remaining 4 are not in
  this clone and are **unmeasured**: `76_devanagari_table` (143), `40_devanagari_shaping_font`
  (126), `78_mixed_english_devanagari_line` (83), `413_tagged_pdf_actualtext` (1). The gate means
  they can only move if the census is genuinely short of a *declared* character, and
  `413_tagged_pdf_actualtext` is the one to watch (a tagged PDF's `/ActualText` is normally a
  replacement for a ligature or an artefact, not for a glyph PyMuPDF dropped). None of the other
  three failing `.txt` documents (`Prakashan_Print_Fidelity_Handbook`, `eq-inline-01`,
  `legal-pleading-us-02`) has any `/ActualText` — measured on their PDFs in
  `benchmarks/corpus-extra` — so no other failing row can be touched, for better or worse.

**Not measured here** (the clone does not contain the 244 source PDFs, only 34 of them and the 244
`.txt` files): the full `verify_txt.compare()` sweep over all 244. The run that lands this must
re-score `tools/p2w-bench/txt/RANKING-TXT.csv` and confirm 240 → 241 clean with zero new failures.

---

## 5. Verdict

| question | answer |
|---|---|
| implementable as one change to `verify_txt.py`? | **YES** — two helpers + one block in `glyph_truth` + one `stats` key |
| the change the finding asks for (census rebuilt from `get_texttrace()`)? | **No** — measured to move 7 of 8 marked-up documents' census for no verdict gain |
| the change that closes the row? | a 4th rule in `glyph_truth` that **inserts** the declared character the substitution swallowed, from a content-order `/ActualText` walk over trace glyph ordinals |
| breaks rules 1–3 / the 244 census? | No: rules 1–3 read `rawdict`, untouched; 33 of 34 local documents byte-identical |
| t12 on script-telugu-03 after the change? | **PASS** — `(1029, 0)`; t07 869 → 870, still PASS; 10 of 12 checks unchanged |
| risk left | the 4 `/ActualText` documents not in this clone; full-corpus re-score of `RANKING-TXT.csv` |

Every number above comes from a working prototype of the patch built and measured in the sandbox
against a read-only clone of the repo (the clone was not edited, nothing was committed or pushed);
the prototype is a scratch copy, not part of this deliverable.
