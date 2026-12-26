#!/usr/bin/env python3
"""
verify_txt.py - does the .txt describe the same document as the source PDF?

WHY THIS EXISTS
  The pipeline measures the .docx path and nothing else. 59 checks compare the source
  PDF with the PDF Google exports from our .docx, and the .txt is never opened. So the
  fixer cannot improve it: a defect it cannot see is a defect it cannot fix, and the
  .txt could break outright without a single number moving.

  This is the second verifier. It reads the same source PDF, reads the .txt the engine
  wrote, and answers the things a text file can actually carry:

      text accuracy   the same words, with nothing lost
      position        a line's x survives as its leading spaces
      symbols         the characters a PDF can carry, not just ASCII
      structure       every text line the page drew is still a line of the .txt
      encoding        the file is UTF-8 and carries no replacement character
      symbol counts   each symbol arrives as many times as the page drew it
      line order      the lines arrive in the order the page drew them
      page furniture  one copy of each running head per page it belongs to
      page complete   every page contributes a line
      page breaks     N pages carry N-1 U+000C separators
      word invention  no word the source never drew
      amount columns  money columns stay right-aligned

CONSOLIDATION - 2026-11-15
  Six independent improvements were measured and clean and none of them could land: five
  of them had each claimed the name t08 and all six edited the same three places. This
  file is the one coherent verifier they became, and the order below is the order the
  measurements said they must be applied in:

      1. the two rebuilds   t03_symbols and t06_encoding now read GLYPH TRUTH, and both
                            of them rewrite _src_text(), which three of the additive
                            checks read. Rebuilds first, or the additive checks read a
                            source side that is about to change under them.
      2. t11_page_breaks    adds no line to any .txt; it changes no existing line, so it
                            cannot move any other check's number.
      3. t09_page_furniture
      4. t10_page_completeness
      5. t08_line_order     (was five different checks all called t08; it is the one
                            that becomes the line-order check)
      6. t12_word_invention
      7. t13_amount_columns

  Ids are unique and are not reused: t08_line_order, t09_page_furniture,
  t10_page_completeness, t11_page_breaks, t12_word_invention, t13_amount_columns.

  Two decisions taken before the consolidation, applied here:
    * t05_completeness is RETIRED. Three agents measured it subsumed by t01 - it fails
      0 of 211 documents and it passes a file that carries one word of eighty. It was
      not deleted from history, it is gone from CHECKS, and it no longer pads the
      denominator with a check that cannot fail.
    * t04_structure is DEMOTED, not deleted. It changes verdict on 0 of 844 mutants, so
      it cannot be the primary structure check; t08_line_order is. t04 keeps the one
      question nothing else asks (a ratio of lines), and its result is reported as a
      check and not as the verdict.

  THE DENOMINATOR MOVED, AND THAT IS THE POINT. The old universe was 211 documents x 7
  checks = 1477, of which t03 and t07 were vacuous on 74 documents each - 148 of those
  1477 were checks that judged nothing. Every JSON now carries "applicable" beside
  "total" and every check carries its own "applicable" flag, so a check that judges 19
  documents cannot read like one that judges 211.

THE SOURCE SIDE IS GLYPH TRUTH
  t03 and t06 used to ask their question of page.get_text(), which is the PDF's
  DECLARATION - a /ToUnicode map if there is one, otherwise the /Encoding. A declaration
  is a claim about the glyphs and a claim can be wrong; when it is, the symbol checks are
  the ones that go quiet, because they are the ones whose whole subject is a character
  the declaration did not mention. The rebuild walks the page content and each widget's
  selected appearance stream, reads /BaseFont and /Encoding from the font dictionary, and
  decodes a standard symbol face through the published Annex D table for that face,
  ignoring the declaration. See the note above glyph_truth() for its measured scope on
  this corpus, which is narrower than the rebuild deserves and is stated rather than
  implied.

WHAT IT DOES NOT MEASURE
  Fonts and colours. A .txt has neither, and a number for them would mean nothing.

  The row-per-line format. Whether a table row should arrive as one line or as one line
  per cell is a separate format change with its own ratchet consequence, and this file
  keeps the current format's answer (one line per drawn line).

USAGE
  python3 verify_txt.py <source.pdf> <output.txt>
  python3 verify_txt.py <source.pdf> <output.txt> --json out.json
  python3 verify_txt.py --list-checks

  Exit 0 every applicable check passed, 1 at least one failed, 2 could not run.
"""
import json
import os
import re
import sys

# ---------------------------------------------------------------------------
# Adobe's published standard encodings, Annex D of PDF 32000-1, as code -> Unicode.
# ---------------------------------------------------------------------------
# Generated from the published table (reportlab's _fontdata_enc_symbol, which IS that
# table) resolved through the Adobe Glyph List, then embedded here so a measurement run
# needs nothing installed that the pod might not have. 0 means the code is unassigned.
#
# ZapfDingbats is absent on purpose: its glyph names are a1..a191, they are not in the
# Adobe Glyph List, and nothing shipped in this environment carries the mapping. A
# ZapfDingbats span therefore falls back to its declaration and is counted as an
# undeclared face rather than decoded through a table guessed at from memory.

SYMBOL_ENCODING = [
    0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0,
    0x0020, 0x0021, 0x2200, 0x0023, 0x2203, 0x0025, 0x0026, 0x220B,
    0x0028, 0x0029, 0x2217, 0x002B, 0x002C, 0x2212, 0x002E, 0x002F,
    0x0030, 0x0031, 0x0032, 0x0033, 0x0034, 0x0035, 0x0036, 0x0037,
    0x0038, 0x0039, 0x003A, 0x003B, 0x003C, 0x003D, 0x003E, 0x003F,
    0x2245, 0x0391, 0x0392, 0x03A7, 0x2206, 0x0395, 0x03A6, 0x0393,
    0x0397, 0x0399, 0x03D1, 0x039A, 0x039B, 0x039C, 0x039D, 0x039F,
    0x03A0, 0x0398, 0x03A1, 0x03A3, 0x03A4, 0x03A5, 0x03C2, 0x2126,
    0x039E, 0x03A8, 0x0396, 0x005B, 0x2234, 0x005D, 0x22A5, 0x005F,
    0xF8E5, 0x03B1, 0x03B2, 0x03C7, 0x03B4, 0x03B5, 0x03C6, 0x03B3,
    0x03B7, 0x03B9, 0x03D5, 0x03BA, 0x03BB, 0x00B5, 0x03BD, 0x03BF,
    0x03C0, 0x03B8, 0x03C1, 0x03C3, 0x03C4, 0x03C5, 0x03D6, 0x03C9,
    0x03BE, 0x03C8, 0x03B6, 0x007B, 0x007C, 0x007D, 0x223C, 0,
    0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0,
    0x20AC, 0x03D2, 0x2032, 0x2264, 0x2044, 0x221E, 0x0192, 0x2663,
    0x2666, 0x2665, 0x2660, 0x2194, 0x2190, 0x2191, 0x2192, 0x2193,
    0x00B0, 0x00B1, 0x2033, 0x2265, 0x00D7, 0x221D, 0x2202, 0x2022,
    0x00F7, 0x2260, 0x2261, 0x2248, 0x2026, 0xF8E6, 0xF8E7, 0x21B5,
    0x2135, 0x2111, 0x211C, 0x2118, 0x2297, 0x2295, 0x2205, 0x2229,
    0x222A, 0x2283, 0x2287, 0x2284, 0x2282, 0x2286, 0x2208, 0x2209,
    0x2220, 0x2207, 0xF6DA, 0xF6D9, 0xF6DB, 0x220F, 0x221A, 0x22C5,
    0x00AC, 0x2227, 0x2228, 0x21D4, 0x21D0, 0x21D1, 0x21D2, 0x21D3,
    0x25CA, 0x2329, 0xF8E8, 0xF8E9, 0xF8EA, 0x2211, 0xF8EB, 0xF8EC,
    0xF8ED, 0xF8EE, 0xF8EF, 0xF8F0, 0xF8F1, 0xF8F2, 0xF8F3, 0xF8F4,
    0, 0x232A, 0x222B, 0x2320, 0xF8F5, 0x2321, 0xF8F6, 0xF8F7,
    0xF8F8, 0xF8F9, 0xF8FA, 0xF8FB, 0xF8FC, 0xF8FD, 0xF8FE, 0,
]

# ---------------------------------------------------------------------------
# The rest of this file
# ---------------------------------------------------------------------------

# How far a line's leading spaces may sit from where its x says it should be. One
# character of slack absorbs the rounding in x/charW without hiding a shifted column.
POS_TOLERANCE = 2
# How far two estimates of a character width may differ before the columns disagree. See t02.
POS_DRIFT = 0.08
# A character width outside this range is a collapsed fit, not a document. Body text is 2-20 pt.
POS_MID_MIN = 2.0
POS_MID_MAX = 20.0

# HOW MUCH OF THE PAGE A PASS HAS TO SPEAK FOR.
#
# t02's score is a share: of the pairs it could form, how many sit at the column their x
# says. A share says nothing about how much of the document was examined, and the pairing
# that made the check trustworthy (a text unique on its page on both sides - see
# _unique_pairs) also makes that population small on some documents. Measured 5 Dec over
# the 244-document corpus: eq-display-02 passed on 3 pairs, which is 1.5 % of its drawn
# cells, and 360_restaurant_menu passed on 8 pairs, 11.6 %. A check that looks at one
# line in sixty and reports PASS is not a weak check, it is a false pass - and by the
# standing rule a check that always passes is worse than no check.
#
# SO A DOCUMENT BELOW THIS FLOOR ABSTAINS INSTEAD OF PASSING. The number is the corpus's
# own tenth percentile of coverage, not a preference: measured with the reference
# implementation over all 244 documents, coverage runs p10 22.2 %, median 74.3 %,
# p90 95.7 %. The bottom decile of the corpus is therefore the point where this check
# stops describing the page and starts describing a corner of it, and the floor is set
# there (22.2 rounded down to 22, so that a document sitting exactly on the decile is
# not excluded by rounding). See FINDINGS/TXT-T02-UNIQUE-PAIRING.py for the full
# distribution and the sensitivity of the count to the floor.
#
# IT CAN ONLY WITHHOLD A PASS. A document whose pairs disagree (share below the 90 % bar)
# FAILS whatever its coverage: abstaining there would hide a defect the check has already
# seen, which is the failure mode this floor exists to prevent, in the other direction.
COVERAGE_MIN = 22.0

# A page that drew N text lines should arrive as N lines of the .txt, because that is
# what TxtWriter writes: one line per paragraph line, and one line per table cell
# (appendTable - "every line the PDF drew stays a line of its own"). The ratio is
# therefore expected to be exactly 1, and this is only the room the engine's own model
# needs to split or join a drawn line: appendTable splits a cell on "\n", so a cell the
# model re-wrapped arrives as two lines from one drawn line, and a paragraph the model
# joins from several columns arrives as one line from two or more. Measured on the
# densest real document to hand (350_question_paper, 104 drawn lines -> 112 txt lines)
# that drift is 8 %. 1.5 is half again either way - six times the drift actually
# observed - and still catches the fault this check exists for: twenty rows glued onto
# one line is a ratio of 0.02.
MAX_LINE_DRIFT = 1.5

# Two copies of one character this close in x and y are one character drawn twice - the
# half point PdfToWord.dedupe() uses (PdfToWord.java:3453, DUPLICATE_TOL = 0.5f).
DUP_TOL = 0.5

# A glyph that advances the pen by nothing occupies no horizontal space in the text layer.
# Shaping engines emit one of these beside the real glyph they belong to, so the page draws
# ONE character while the text layer carries TWO. See the second census in glyph_truth().
ZERO_ADV_TOL = 0.05

# Words that survive, as a share of the source's words.
# THE BAR IS 99 %, NOT 98 %. A document is fixed only when it matches the original at 99 % or
# better, and t01 was passing anything at or above 98 - so a .txt that lost one word in fifty was
# counted clean while sitting a full percentage point under the bar the whole pipeline is judged on.
# Measured 19 Nov: 6 documents fail t01; with this bar the ones between 98 and 99 fail too, which is
# the correct outcome rather than a regression.
MIN_ACCURACY = 99.0

# Where a running head or a page number lives: the top and bottom band of the page, as
# a share of page height. Furniture outside these bands is not furniture - a heading
# that happens to repeat on three pages is a heading.
FURNITURE_BAND = 0.12

# An element has to repeat on this many pages before it is furniture. Two pages is a
# coincidence, and on a two-page document every repeated line would qualify.
FURNITURE_MIN_PAGES = 3

# The page separator the .txt format carries: one U+000C between consecutive pages, so a
# document of N pages carries N-1 of them.
PAGE_BREAK = "\u000c"

# t12 is gated on CHARACTERS, not words, and this is the number. A document of a dozen
# characters - a stamp, a page number on its own - cannot distinguish a word the writer
# invented from a word the source drew, because every token in it is unique and the
# comparison has no population. 200 characters is the smallest size at which the corpus
# has a document whose .txt is faithful to the last word, so the gate is measured rather
# than chosen: below it, this check abstains and says so.
WORD_INVENTION_MIN_CHARS = 200

# An amount column needs this many rows before it is a column rather than three numbers
# that happen to share an edge.
AMOUNT_MIN_ROWS = 3

# An amount, anchored at the end of a line. It must carry a two-decimal tail, which is
# what separates a money column from a column of years, counts or page numbers: "2024"
# at the end of a line is not an amount and must not be aligned like one. Both western
# grouping (1,234,567.89) and Indian grouping (12,34,567.89) are accepted, because the
# corpus is Indian and a lakh separator is not a malformed thousand separator.
AMOUNT_RE = re.compile(
    r"(?:[\u20b9$\u20ac\u00a3\u00a5]\s*)?"
    r"(?:\d{1,3}(?:,\d{3})+|\d{1,2}(?:,\d{2})+,\d{3}|\d+)"
    r"\.\d{2}$")

# The checks, in the order they run. t05_completeness is absent on purpose: three
# independent measurements found it subsumed by t01 (it fails 0 of 211 documents and
# passes a file that carries one word of eighty), so it was retired rather than left in
# to pad the denominator. t04_structure is present but demoted - it changes verdict on 0
# of 844 mutants, so it cannot be the primary structure check and t08_line_order is.
CHECKS = ["t01_word_accuracy", "t02_position", "t03_symbols",
          "t04_structure",
          "t06_encoding", "t07_symbol_counts",
          "t08_line_order", "t09_page_furniture", "t10_page_completeness",
          "t11_page_breaks", "t12_word_invention", "t13_amount_columns"]

# What each check is, for --list-checks and for anyone reading a JSON a year from now.
ABOUT = {
    "t01_word_accuracy": "the source's words survive, 99 % of them",
    "t02_position": "a line's x survives as its leading spaces",
    "t03_symbols": "every character the page DRAWS survives, read from the glyphs",
    "t04_structure": "line count against drawn-line count (demoted, not primary)",
    "t06_encoding": "the bytes decode as the UTF-8 the writer declares",
    "t07_symbol_counts": "each symbol arrives as many times as the page drew it",
    "t08_line_order": "lines arrive in the order the page drew them",
    "t09_page_furniture": "one copy of each running head per page it belongs to",
    "t10_page_completeness": "every page of the source contributes a line",
    "t11_page_breaks": "N pages carry N-1 U+000C separators",
    # The unit is the CHARACTER, not the token: see the note at the check itself. A word
    # boundary is where the two sides are allowed to disagree; a character is not.
    "t12_word_invention": "the .txt carries no character the source never drew",
    "t13_amount_columns": "amount columns stay right-aligned",
}


# The glyph-truth statistics of the last compare(), for the JSON. Kept beside the
# function that fills it rather than returned, so compare()'s contract stays the one
# every caller and test already uses: {id: (source, txt, passed, applicable)}.
_LAST_TRUTH = {}


# A CONTROL CHARACTER IS A SEPARATOR, NOT A WORD AND NOT PART OF ONE.
#
# Some PDFs declare U+0000 for a glyph the page really draws, because the glyph has no
# Unicode of its own: the space between two words on a two-column survey row, the bullet
# in a table, the empty cell of a passport MRZ band. The DECLARATION is a gap; the page
# is not. `\S+` treats U+0000 as an ordinary character, so
#
#     'Strongly\x00agree'          one token that no .txt can ever contain
#     '\x00\x00\x00\x00PHOTOGRAPH'  a word welded to eight declaration gaps
#     '\x00'                        a "word" that is not a word at all
#
# and t01 charges every one of them as lost text. A .txt cannot carry U+0000 - it is not
# a character a text file has - so every such token was a guaranteed lost word on every
# document that declares one, and the check was failing documents for the file format's
# limits rather than for the writer's fidelity.
#
# Splitting is the right repair and dropping is not: the glyph occupies the position a
# SPACE occupies, so 'Strongly\x00agree' is two words the page drew, not one word spelled
# 'Stronglyagree'. Measured on the 213-document corpus: 6 documents declare a control
# character inside a source token, and this changes the word list of those 6 and no other.
# By construction it can only LOWER the lost count - it removes source tokens and adds
# none - so no document can regress. Three of the ten t01 failures go to 100.0:
# 79_inr_indian_digit_grouping_table 91.9, 391_survey_questionnaire_grid 97.5,
# 406_passport_mrz_page 98.5.
#
# U+000C is included: _txt_lines has already split the .txt on the page separator, so a
# form feed reaching here is a stray, and it separates rather than joins.
_CTL = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f]")

# Any character that a bidirectional algorithm lays out right to left. Used only to decide
# whether a run's leading spaces can be read as an indent on the left (see _src_runs).
_RTL_CHARS = re.compile("[\u0590-\u08ff\ufb1d-\ufdff\ufe70-\ufefc]")


def _words(s):
    return re.findall(r"\S+", _CTL.sub(" ", s or ""))


def _strip_punct(w):
    """A word with its surrounding punctuation removed, lowercased.

    The comparison t12 makes is about WORDS, and a writer that moves a comma from the
    end of one token to the start of the next has not invented anything. Case is folded
    for the same reason: a heading set in caps on the page and in sentence case in the
    .txt is a different fault, and t01 already owns it.
    """
    return w.strip(".,;:!?()[]{}\"'\u201c\u201d\u2018\u2019\u00ab\u00bb-").lower()


# ---------------------------------------------------------------------------
# GLYPH TRUTH - the source side, rebuilt
# ---------------------------------------------------------------------------
# t03 and t06 used to ask their question of page.get_text(), which is the PDF's
# DECLARATION: a /ToUnicode map if the file has one, and otherwise the /Encoding. A
# declaration is a claim about the glyphs, and a claim can be wrong. When it is, every
# check downstream inherits the error, and the symbol checks are the ones that go quiet:
# a page that draws a degree sign through a Symbol face whose encoding is declared as
# WinAnsi declares "40C" and draws "40°C", so t03 sees no symbol, judges nothing, and
# reports a clean sheet on a document it never examined.
#
# The rebuild reads the truth instead of the claim:
#
#   * walk the page's content - every span of every glyph, and every widget's selected
#     appearance stream, which is where a filled form's text lives and where
#     get_text() does not look;
#   * read /BaseFont and /Encoding from the font dictionary itself;
#   * when the face is a standard symbol face, decode the code through the published
#     Annex D table for that face, IGNORING the declaration entirely;
#   * otherwise the declaration stands, because for a single-byte encoding the encoding
#     IS the mapping and there is nothing further to read.
#
# MEASURED SCOPE, and it is narrower than the rebuild deserves. On the 211-document
# corpus this changes no character: no document uses a Symbol or ZapfDingbats face, the
# only single-byte fonts are the non-embedded base-14 Type1 faces whose /Encoding and
# declaration already agree, and the Type0 subsets carry stripped cmaps and no glyph
# names, so gid -> Unicode is not recoverable for them at all. The rebuild is therefore
# exercised by the fixture in test_txt_checks.py (a Symbol face declared WinAnsi, which
# the declaration reads as "a b g" and the glyphs read as alpha beta gamma) and by no
# corpus document. That is stated here rather than implied by a green number.
#
# ZapfDingbats is not decoded. Its glyph names are a1..a191, they are not in the Adobe
# Glyph List, and the mapping is not recoverable from anything shipped in this
# environment, so a ZapfDingbats span falls back to its declaration and is counted in
# glyphs_undeclared_face rather than silently guessed at.

# Adobe's published Symbol encoding, Annex D, as code -> Unicode. Generated from the
# published table (reportlab's _fontdata_enc_symbol, which is that table) and the Adobe
# Glyph List, then embedded so this file has no dependency that a measurement run might
# not have installed.
SYMBOL_FACES = ("symbol",)
ZAPF_FACES = ("zapfdingbats",)


def _annex_d(basefont):
    """The Annex D table for a standard symbol face, or None.

    The subset prefix (ABCDEF+Symbol) is stripped: a subset of Symbol is still Symbol,
    and its encoding is still the one Annex D publishes for that face.
    """
    if not basefont:
        return None
    face = re.sub(r"^[A-Z]{6}\+", "", basefont).strip().lower()
    face = re.sub(r"[^a-z]", "", face)
    if face in SYMBOL_FACES or face.startswith("symbol"):
        return SYMBOL_ENCODING
    # ZapfDingbats deliberately not decoded - see the note above.
    return None


def _unnameable_codes(doc, xref):
    """The codes whose /ToUnicode answers U+FFFD: the font says it cannot name them.

    A Type0/Identity-* font whose CMap maps a code to FFFD has told the reader, in the
    file's own words, that the code has no Unicode. What an extractor does next decides
    whether the source side is telling the truth: pymupdf falls back to printing the code
    NUMBER as a character, and for a ligature glyph that is a letter that does not exist.

    MEASURED on the two bank forms in benchmarks/realworld/. Effra's subset maps CIDs
    0x123, 0x124, 0x126, 0x127 to FFFD and the page draws them 127 times each; the glyphs
    are ff, fi, ffi and ffl (read from the FontFile2 outlines - see
    FINDINGS/ligature-identity-UNRECOVERABLE-2340.md), so the raw-code fallback turns
    "Office" into "O\u0123ce" and "Staff" into "Sta\u0123". Counting that invented letter
    as a word the .txt must carry accuses the writer of losing a word that neither side
    could name: the writer emits U+FFFD for the same glyph, which is the honest character
    for a code the font declines to name.

    So the source side emits U+FFFD too, and the defect stays owned by t06_encoding,
    which counts U+FFFD in the .txt and still fails these documents. This is not a fix to
    the conversion - it stops one fault being counted as four.
    """
    codes = set()
    try:
        kind, val = doc.xref_get_key(xref, "ToUnicode")
    except Exception:
        return codes
    if kind != "xref":
        return codes
    m = re.match(r"\s*(\d+)\s+\d+\s+R", val or "")
    if not m:
        return codes
    try:
        raw = doc.xref_stream(int(m.group(1)))
    except Exception:
        return codes
    if not raw:
        return codes
    body = raw.decode("latin-1", "replace")
    for blk in re.findall(r"beginbfchar(.*?)endbfchar", body, re.S):
        for src, dst in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", blk):
            if dst.upper().strip("0") == "":
                continue
            if int(dst, 16) == 0xFFFD:
                codes.add(int(src, 16))
    for blk in re.findall(r"beginbfrange(.*?)endbfrange", body, re.S):
        for lo, hi, dst in re.findall(
                r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", blk):
            if int(dst, 16) == 0xFFFD:
                codes.update(range(int(lo, 16), int(hi, 16) + 1))
    return codes


# ---- LIGATURE IDENTITY FROM THE GLYPH PROGRAM -----------------------------------
#
# A Type0 font whose /ToUnicode answers U+FFFD has said, in the file's own words, that
# the CODE has no Unicode. For the Latin ligatures that is true of the code and false of
# the glyph: the page draws ff, fi, fl, ffi or ffl, and both a reader and this verifier
# were showing a replacement character for it. Measured 22 Dec on
# 041122-Account_Opening_Form: 127 of them, so the .txt read "Please �ll up" where
# the page prints "fill up".
#
# THE WIDTH CANNOT DECIDE IT and this is the measurement that says so: fi(552) sits 10
# units from fl(542) and ffi(882) sits 10 from ffl(872), so a nearest-width rule answers
# two of the four wrongly - it gives fl for the code that is fi and ffl for the one that
# is ffi. The OUTLINE decides it, because each letter of the ligature contributes one
# stem at the baseline and the ink above a stem names the letter:
#
#     two intervals on a ray through the stem  -> i   (stem stops at the x-height, dot
#                                                     floats above it)
#     one interval reaching the ascender       -> l
#     one interval stopping at the x-height    -> f   (the stem runs into the top arc)
#
# Both numbers are read from the font's own f and l glyphs, so nothing is tuned to one
# document. The writer resolves the same four codes by the same rule from the same glyph
# program (PdfToWord.ligatureThroughGlyphs), which is what keeps the two sides agreeing
# on "f"+"i" instead of on U+FFFD.
_LIG_CACHE = {}


def _glyph_edges(glyf, gname):
    """Every contour of a glyph as straight segments, in font units, composites resolved."""
    coords, end_pts, _flags = glyf[gname].getCoordinates(glyf)
    pts = list(coords)
    out = []
    start = 0
    for end in end_pts:
        n = end - start + 1
        if n >= 2:
            for i in range(n):
                a = start + i
                b = start + ((i + 1) % n)
                out.append((pts[a][0], pts[a][1], pts[b][0], pts[b][1]))
        start = end + 1
    return out


def _ink_runs(edges, y):
    """Ink runs on a horizontal line, as (x0, x1) pairs, left to right."""
    xs = []
    for (x1, y1, x2, y2) in edges:
        if (y1 > y) != (y2 > y):
            dy = y2 - y1
            if dy:
                xs.append(x1 + (y - y1) * (x2 - x1) / dy)
    xs.sort()
    return [(xs[i], xs[i + 1]) for i in range(0, len(xs) - 1, 2)]


def _ink_on_ray(edges, x):
    """Ink intervals along a vertical ray, as (yBottom, yTop) pairs, bottom to top."""
    ys = []
    for (x1, y1, x2, y2) in edges:
        if (x1 > x) != (x2 > x):
            dx = x2 - x1
            if dx:
                ys.append(y1 + (x - x1) * (y2 - y1) / dx)
    ys.sort()
    return [(ys[i], ys[i + 1]) for i in range(0, len(ys) - 1, 2)]


def _cmap_named_codes(doc, xref):
    """The codes this font's /ToUnicode CMap names, or None when it carries no CMap.

    `_unnameable_codes` reads the same stream and keeps only the codes that answer
    U+FFFD - the font saying, in its own words, that the code has no Unicode. A CMap can
    also simply OMIT a code, and for that code the font says nothing at all. The two are
    the same admission to a reader: there is no Unicode for it. Measured 24 Dec on
    Prakashan_Print_Fidelity_Handbook: 72 drawn glyphs on pages 1 and 8 in 14 Identity-H
    faces, 43 distinct codes (0x25B, 0x3CC, ...), none of them named by its CMap and none
    answering U+FFFD, so `_unnameable_codes` never saw one of them.
    """
    codes = set()
    try:
        kind, val = doc.xref_get_key(xref, "ToUnicode")
    except Exception:
        return None
    if kind != "xref":
        return None
    m = re.match(r"\s*(\d+)\s+\d+\s+R", val or "")
    if not m:
        return None
    try:
        raw = doc.xref_stream(int(m.group(1)))
    except Exception:
        return None
    if not raw:
        return None
    body = raw.decode("latin-1", "replace")
    for blk in re.findall(r"beginbfchar(.*?)endbfchar", body, re.S):
        for src, dst in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", blk):
            codes.add(int(src, 16))
    for blk in re.findall(r"beginbfrange(.*?)endbfrange", body, re.S):
        for lo, hi, dst in re.findall(
                r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", blk):
            codes.update(range(int(lo, 16), int(hi, 16) + 1))
    return codes


def _glyph_name_unicode(doc, font_xref, codes):
    """{code: chr} for the codes whose GLYPH NAME names a Unicode, from the font program.

    A code its /ToUnicode omits is not always unnameable: the embedded program can still name
    the glyph (`uni0CBE`, `uni09C7`, `uni0AA4`, ...). Measured 24 Dec on
    Prakashan_Print_Fidelity_Handbook: 6 of the 43 CMap-omitted codes are named this way, and
    the page draws 3 characters through them that the .txt is genuinely missing (Kannada matra
    U+0CBE twice, Bengali vowel sign U+09C7 once) - the writer drops the glyph. Removing those
    from the source census as well would silence a real loss, so they are named here and the
    source keeps asserting a character for them.
    """
    out = {}
    if not codes:
        return out
    try:
        from fontTools.ttLib import TTFont
        import io as _io
        fd = doc.xref_get_key(font_xref, "DescendantFonts")
        desc_xref = None
        m = re.match(r"\s*\[?\s*(\d+)\s+\d+\s+R", fd[1] or "") if fd[0] in ("xref", "array") else None
        if m:
            desc_xref = int(m.group(1))
            try:
                obj = doc.xref_object(desc_xref) or ""
            except Exception:
                obj = ""
            if obj.strip().startswith("["):
                m2 = re.search(r"(\d+)\s+\d+\s+R", obj)
                if m2:
                    desc_xref = int(m2.group(1))
        fd_xref = None
        for cand in (desc_xref, font_xref):
            if cand is None:
                continue
            k = doc.xref_get_key(cand, "FontDescriptor")
            mm = re.match(r"\s*(\d+)\s+\d+\s+R", k[1] or "")
            if mm:
                fd_xref = int(mm.group(1))
                break
        if fd_xref is None:
            return out
        k = doc.xref_get_key(fd_xref, "FontFile2")
        mm = re.match(r"\s*(\d+)\s+\d+\s+R", k[1] or "")
        if not mm:
            return out
        raw = doc.xref_stream(int(mm.group(1)))
        if not raw:
            return out
        order = TTFont(_io.BytesIO(raw)).getGlyphOrder()
        gl = _glyph_names()
        for c in codes:
            if c is None or c < 0 or c >= len(order):
                continue
            nm = order[c] or ""
            u = None
            if nm.startswith("uni") and len(nm) == 7:
                try:
                    u = int(nm[3:], 16)
                except ValueError:
                    u = None
            elif nm.startswith("u") and 5 <= len(nm) <= 7:
                try:
                    u = int(nm[1:], 16)
                except ValueError:
                    u = None
            if u is None:
                u = gl.get(nm)
            if u:
                out[c] = chr(u)
    except Exception:
        pass
    return out


def _stem_signature(edges, run):
    """(intervals on the ray through the stem, top of the lowest interval)."""
    iv = _ink_on_ray(edges, run[0] + 0.1 * (run[1] - run[0]))
    return len(iv), (iv[0][1] if iv else 0.0)


def _ligature_map(doc, font_xref, codes):
    """{code: "ff"|"fi"|"fl"|"ffi"|"ffl"} for the codes this font maps to U+FFFD.

    A code whose outline does not read as a composition of f, i and l is left out of the
    map and keeps U+FFFD: the rule names what it can prove and admits the rest.
    """
    key = (id(doc), font_xref)
    if key in _LIG_CACHE:
        return _LIG_CACHE[key]
    out = {}
    _LIG_CACHE[key] = out
    try:
        from fontTools.ttLib import TTFont
        import io as _io
        # the embedded program, through the descendant font's descriptor
        fd = doc.xref_get_key(font_xref, "DescendantFonts")
        desc_xref = None
        m = re.match(r"\s*\[?\s*(\d+)\s+\d+\s+R", fd[1] or "") if fd[0] in ("xref", "array") else None
        if m:
            desc_xref = int(m.group(1))
            # the key may point at the ARRAY ("[ 134 0 R ]"), not at the CIDFont
            try:
                obj = doc.xref_object(desc_xref) or ""
            except Exception:
                obj = ""
            if obj.strip().startswith("["):
                m2 = re.search(r"(\d+)\s+\d+\s+R", obj)
                if m2:
                    desc_xref = int(m2.group(1))
        fd_xref = None
        for cand in (desc_xref, font_xref):
            if cand is None:
                continue
            k = doc.xref_get_key(cand, "FontDescriptor")
            m = re.match(r"\s*(\d+)\s+\d+\s+R", k[1] or "")
            if m:
                fd_xref = int(m.group(1))
                break
        if fd_xref is None:
            return out
        k = doc.xref_get_key(fd_xref, "FontFile2")
        m = re.match(r"\s*(\d+)\s+\d+\s+R", k[1] or "")
        if not m:
            return out
        raw = doc.xref_stream(int(m.group(1)))
        if not raw:
            return out
        ttf = TTFont(_io.BytesIO(raw))
        glyf = ttf["glyf"]
        order = ttf.getGlyphOrder()
        # the f, i and l anchors, through this font's own ToUnicode
        anchors = {}
        k = doc.xref_get_key(font_xref, "ToUnicode")
        m = re.match(r"\s*(\d+)\s+\d+\s+R", k[1] or "")
        if m:
            body = doc.xref_stream(int(m.group(1)))
            body = (body or b"").decode("latin-1", "replace")
            for blk in re.findall(r"beginbfchar(.*?)endbfchar", body, re.S):
                for src, dst in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", blk):
                    if len(dst) == 4:
                        ch = chr(int(dst, 16))
                        if ch in ("f", "i", "l"):
                            anchors.setdefault(ch, int(src, 16))
        if "f" not in anchors or "l" not in anchors:
            return out
        # /CIDToGIDMap is /Identity on every font this rule is for, so the code is the gid.
        e_f = _glyph_edges(glyf, order[anchors["f"]])
        e_l = _glyph_edges(glyf, order[anchors["l"]])
        top_l = max(max(s[1], s[3]) for s in e_l) if e_l else 0
        if top_l <= 0:
            return out
        y_scan = 0.03 * top_l
        r_f, r_l = _ink_runs(e_f, y_scan), _ink_runs(e_l, y_scan)
        if len(r_f) != 1 or len(r_l) != 1:
            return out
        top_f = _stem_signature(e_f, r_f[0])[1]
        top_l = _stem_signature(e_l, r_l[0])[1]
        if top_l <= top_f:
            return out
        threshold = 0.5 * (top_f + top_l)
        for code in codes:
            if code <= 0 or code >= len(order):
                continue
            e = _glyph_edges(glyf, order[code])
            runs = _ink_runs(e, y_scan)
            if len(runs) < 2 or len(runs) > 3:
                continue
            letters = []
            for run in runs:
                k_n, top = _stem_signature(e, run)
                if k_n == 2:
                    letters.append("i")
                elif k_n == 1:
                    letters.append("l" if top >= threshold else "f")
                else:
                    letters = []
                    break
            word = "".join(letters)
            if word in ("ff", "fi", "fl", "ffi", "ffl"):
                out[code] = word
    except Exception:
        return out
    return out


def _single_byte_code(ch, encoding):
    """The code a declared character stood for, under a single-byte encoding.

    The glyph walk gives (unicode, gid) per glyph, and gid is a glyph index, not the code
    the content stream used: for the base-14 faces the two differ. The code is what
    Annex D is indexed by, so it has to be recovered, and it is recovered from the
    encoding the font declares - which is the one thing about the declaration that is
    still read, because /Encoding is a statement about CODES and the claim under test is
    about GLYPHS.
    """
    if not ch:
        return None
    codec = {"winansiencoding": "cp1252",
             "macromanencoding": "mac_roman",
             "standardencoding": "latin-1",
             "pdfdocencoding": "latin-1"}.get((encoding or "").strip("/").lower())
    if not codec:
        return None
    try:
        b = ch.encode(codec)
    except (UnicodeEncodeError, LookupError):
        return None
    return b[0] if len(b) == 1 else None


# A FONT THAT NAMES ITS GLYPHS IS EVIDENCE THE DECLARATION DOES NOT CARRY.
#
# Measured 06 Dec on the four eq-* documents. CMEX10/CMSY10/CMMI10 carry a PARTIAL
# /ToUnicode, so the extractor falls back to the bare code and the source side reads
# chr(90)="Z", chr(88)="X", chr(112)="p", chr(12)="\x0c" where the page draws
# integral, summation, radical, vextendsingle. The font itself says what those codes are,
# in its own encoding array: `dup 90 /integraldisplay put`. PDFBox - the writer - resolves
# exactly that way, through the glyph NAME and a published name->Unicode list, which is why
# the .txt holds the correct character and the source side charged it as invented.
#
# The rule is keyed on the FONT, never on a document: a code the CMap did not map is read
# through the glyph's name, and the name is resolved through Adobe's published "additional"
# glyph list - the same list PDFBox merges into its own default. It cannot move ordinary
# English text: a Latin face names its codes the way they already read (/A -> A, /comma ->
# comma), so the substitution is empty unless the name disagrees with the code, which is
# precisely the case where the declaration is wrong. Blast radius measured over the corpus
# is the four eq-* documents (see FINDINGS/TXT-EQ-SYMBOLS-ARE-AN-UNNAMED-CODE-06DEC-agent.md).
GLYPH_LIST = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          "glyphlist-additional.txt")
_GLYPH_NAMES = {}


def _glyph_names():
    """{glyph name: codepoint} from the published PDFBox additional glyph list."""
    if _GLYPH_NAMES:
        return _GLYPH_NAMES
    try:
        with open(GLYPH_LIST, encoding="utf-8", errors="ignore") as fh:
            for line in fh:
                line = line.split("#", 1)[0].strip()
                if not line or ";" not in line:
                    continue
                nm, cp = line.split(";", 1)
                try:
                    _GLYPH_NAMES[nm.strip()] = int(cp.strip(), 16)
                except ValueError:
                    continue
    except Exception:
        pass
    return _GLYPH_NAMES


_DUP_ENC = re.compile(r"dup\s+(\d+)\s*/([A-Za-z0-9_.+-]+)\s+put")


def _font_code_names(doc, xref):
    """{code: glyph name} from the font's own encoding array, or {} when it has none.

    Read from the embedded Type1 program, which is cleartext in these documents. A
    /Encoding in the font DICTIONARY wins when it is a name (WinAnsi etc.) - those are
    standard and already handled by the declaration - so only the builtin array is read
    here, and only for a face that carries one.
    """
    out = {}
    try:
        buf = doc.extract_font(xref)
    except Exception:
        return out
    if not buf or len(buf) < 4 or not buf[3]:
        return out
    try:
        raw = bytes(buf[3])
    except Exception:
        return out
    if b"dup" not in raw:
        return out
    for m in _DUP_ENC.finditer(raw.decode("latin-1", "ignore")):
        try:
            out[int(m.group(1))] = m.group(2)
        except ValueError:
            continue
    return out


def _apply_named_codes(declared_page, raw_spans, named_spans):
    """Replace, in `declared_page`, the codes a font names with the character it names them.

    `named_spans` is [(index into raw_spans, {code: glyph name})]. The substitution is made
    at the ORDINAL of each character among the page's non-whitespace characters, because
    that is the one ordering both readers agree on: the declaration carries the layout, the
    spans carry the characters, and the ordinal survives every space the layout adds.

    Returns (new page text, characters replaced). A character whose name resolves to the
    code it already is - every Latin face - is left exactly as it was.
    """
    gl = _glyph_names()
    # A CONTROL CHARACTER THE FACE NAMES IS A GLYPH, NOT LAYOUT.
    #
    # Ordinals are counted over NON-WHITESPACE characters on both sides: the span list
    # carries the page's own space spans and the declaration carries the layout's spaces,
    # and only the non-space characters are the same stream in the same order.
    #
    # BUT `chr(12)` IS WHITESPACE, and here it is a drawn glyph. Measured 22 Dec on
    # eq-matrix-05: the 44 determinant bars are drawn in SNOMHW+CMEX10, whose own encoding
    # names code 12 `vextendsingle` (U+2223) while its /ToUnicode omits the code, so pymupdf
    # prints the CODE as a character - a form feed - and `if ch.isspace(): continue` skipped
    # every one of them. Instrumented, the arm reported `k=419 total=419 replaced=8`: the
    # ordinals aligned and the substitution ran, and it never saw a single bar.
    #
    # So a character that is whitespace to Python but IS a code this page's faces name is
    # counted and substituted like any other character. The set is built from the faces
    # themselves, so an ordinary space - which no face names - stays layout.
    _glyph_ctl = set()
    for _n in named_spans:
        for _code in (_n[1] or {}):
            try:
                _cc = chr(_code)
            except (ValueError, OverflowError):
                continue
            if _cc.isspace():
                _glyph_ctl.add(_code)

    def _is_layout(ch):
        return ch.isspace() and ord(ch) not in _glyph_ctl

    offsets = []
    total = 0
    for _rb, _rt in raw_spans:
        offsets.append(total)
        total += sum(1 for c in _rt if not _is_layout(c))
    want = {}
    for _i, names in named_spans:
        if _i >= len(raw_spans):
            continue
        _txt = raw_spans[_i][1]
        _off = offsets[_i]
        _j = 0
        for ch in _txt:
            if _is_layout(ch):
                continue
            u = gl.get(names.get(ord(ch), ""))
            if u and u != ord(ch):
                want[_off + _j] = chr(u)
            _j += 1
    if not want:
        return declared_page, 0
    out = []
    k = 0
    replaced = 0
    for ch in declared_page:
        if _is_layout(ch):
            out.append(ch)
            continue
        new = want.get(k)
        if new is not None:
            out.append(new)
            replaced += 1
        else:
            out.append(ch)
        k += 1
    if k != total:
        # The two readings disagree about how many characters the page holds: the ordinal
        # is not a mapping this page can carry, so contribute nothing rather than guess.
        return declared_page, 0
    return "".join(out), replaced


def _named_text(text, names):
    """`text` with every character the font's encoding names read through the glyph list.

    The declaration's character is the CODE for these faces, so `names[code]` is the glyph's
    name and the published list is its character. A name that resolves to the same code -
    every Latin face - leaves the string byte-identical, which is what keeps this rule out
    of ordinary text.
    """
    if not names:
        return text
    gl = _glyph_names()
    out = []
    for ch in text:
        u = gl.get(names.get(ord(ch), ""))
        out.append(chr(u) if u and u != ord(ch) else ch)
    return "".join(out)


def _declared_span(raw_spans, bbox, n, tol=1.5):
    """The DECLARED text of the span drawn at `bbox`, when it holds exactly `n` characters.

    A face whose /ToUnicode omits a code leaves the extractor no character to report, so the
    trace carries U+FFFD while the declaration still holds the bare code as a character
    ('Z' for code 90). The declared text is the only place the code survives, and it is
    what the font's own /Encoding can then name. Paired by box, and only when the lengths
    agree, so a mis-pair contributes nothing.
    """
    for rb, rt in raw_spans:
        if len(rt) == n and all(abs(a - b) <= tol for a, b in zip(rb, bbox or (0, 0, 0, 0))):
            return rt
    return ""


def _font_facts(doc, xref):
    """(basefont, encoding) read from the font dictionary, not from the page's claim."""
    def get(key):
        try:
            kind, val = doc.xref_get_key(xref, key)
        except Exception:
            return ""
        return val if kind in ("name", "string") else ""
    return get("BaseFont"), get("Encoding")


def _ap_selected_xref(doc, widget_xref):
    """The xref of the appearance stream a widget actually SHOWS.

    /AP /N is either a stream or a sub-dictionary keyed by state (/Off, /Yes), and the
    state the reader paints is named by /AS. Reading only the "N N 0 R" form found
    nothing on any checkbox in the corpus, which is why a checkbox's tick never reached
    the source side at all.
    """
    try:
        kind, ap = doc.xref_get_key(widget_xref, "AP")
    except Exception:
        return None
    if kind != "dict":
        return None
    ap = ap or ""
    m = re.search(r"/N\s+(\d+)\s+0\s+R", ap)
    if m:
        return int(m.group(1))
    sub = re.search(r"/N\s*<<(.*?)>>", ap, re.S)
    if not sub:
        return None
    body = sub.group(1)
    state = ""
    try:
        k, v = doc.xref_get_key(widget_xref, "AS")
        if k == "name":
            state = (v or "").lstrip("/")
    except Exception:
        state = ""
    for want in ([state] if state else []) + ["Yes", "On", "Off"]:
        mm = re.search(r"/%s\s+(\d+)\s+0\s+R" % re.escape(want), body)
        if mm:
            return int(mm.group(1))
    return None


def _appearance_dingbat_chars(doc, xref, depth=0, seen=None):
    """Characters an appearance stream draws through a face with NO Annex D table.

    ZapfDingbats names its glyphs a1..a191, those names are not in the Adobe Glyph List,
    and the corpus's two users of the face carry no /ToUnicode, so the only thing left is
    the declaration - and the declaration is a WinAnsi reading of a symbol code. Code
    0x33 therefore arrives as the digit "3" for a glyph the page draws as a tick. That is
    a character the page never drew, and a .txt cannot be required to carry it.

    Recurses into the /XObject a stream invokes, because a checkbox's tick lives one level
    down: the widget's /AP stream draws nothing itself, it runs a 9x9 Form that does.
    """
    from collections import Counter
    if depth > 3:
        return Counter()
    seen = seen if seen is not None else set()
    if xref in seen:
        return Counter()
    seen.add(xref)
    try:
        obj = doc.xref_object(xref)
        raw = doc.xref_stream(xref)
    except Exception:
        return Counter()
    if not raw:
        return Counter()
    body = raw.decode("latin-1")
    out = Counter()
    fonts = {}
    fm = re.search(r"/Font\s*<<(.*?)>>", obj or "", re.S)
    if fm:
        for name, num in re.findall(r"/([A-Za-z0-9]+)\s+(\d+)\s+0\s+R", fm.group(1)):
            fonts[name] = _font_facts(doc, int(num))
    cur = None
    for part in re.split(r"(?=/[A-Za-z0-9]+\s+[\d.]+\s+Tf)", body):
        m = re.match(r"/([A-Za-z0-9]+)\s+[\d.]+\s+Tf", part)
        if m:
            cur = fonts.get(m.group(1))
        if cur is None:
            continue
        base = (cur[0] or "").lstrip("/")
        face = re.sub(r"^[A-Z]{6}\+", "", base)
        if not re.search(r"dingbat", face, re.I):
            continue
        for lit in re.findall(r"\((?:\\.|[^\\()])*\)", part):
            for ch in _pdf_string_unescape(lit[1:-1]):
                out[ch] += 1
    xo = re.search(r"/XObject\s*<<(.*?)>>", obj or "", re.S)
    if xo:
        names = dict(re.findall(r"/([A-Za-z0-9]+)\s+(\d+)\s+0\s+R", xo.group(1)))
        for name in set(re.findall(r"/([A-Za-z0-9]+)\s+Do", body)):
            if name in names:
                out.update(_appearance_dingbat_chars(doc, int(names[name]),
                                                    depth + 1, seen))
    return out


def _ap_stream_text(doc, widget_xref):
    """The text a widget's selected appearance stream draws.

    A filled form field's value is in its appearance stream, not in the page content, and
    get_text() does not read it. The stream carries its own /Resources and its own font,
    so its /BaseFont and /Encoding are read the same way the page's are.
    """
    try:
        kind, ap = doc.xref_get_key(widget_xref, "AP")
    except Exception:
        return ""
    if kind != "dict":
        return ""
    m = re.search(r"/N\s+(\d+)\s+0\s+R", ap or "")
    if not m:
        return ""
    try:
        raw = doc.xref_stream(int(m.group(1)))
    except Exception:
        return ""
    if not raw:
        return ""
    body = raw.decode("latin-1")
    # The stream's own font dictionary: /Resources << /Font << /F1 12 0 R >> >>.
    face = None
    enc = ""
    fm = re.search(r"/Font\s*<<\s*/([A-Za-z0-9]+)\s+(\d+)\s+0\s+R", body)
    if fm:
        face, enc = _font_facts(doc, int(fm.group(2)))
    table = _annex_d(face)
    out = []
    for lit in re.findall(r"\((?:\\.|[^\\()])*\)", body):
        s = _pdf_string_unescape(lit[1:-1])
        for ch in s:
            code = _single_byte_code(ch, enc)
            if table is not None and code is not None and table[code]:
                out.append(chr(table[code]))
            else:
                out.append(ch)
        out.append(" ")
    return "".join(out)


def _pdf_string_unescape(s):
    """The literal-string escapes of PDF 32000-1 7.3.4.2, enough of them to read text."""
    out = []
    i = 0
    while i < len(s):
        c = s[i]
        if c != "\\":
            out.append(c)
            i += 1
            continue
        i += 1
        if i >= len(s):
            break
        e = s[i]
        i += 1
        if e in "nrtbf":
            out.append({"n": "\n", "r": "\r", "t": "\t", "b": "\b", "f": "\f"}[e])
        elif e in "()\\":
            out.append(e)
        elif e.isdigit():
            oct_digits = e
            while i < len(s) and len(oct_digits) < 3 and s[i].isdigit():
                oct_digits += s[i]
                i += 1
            out.append(chr(int(oct_digits, 8) & 0xFF))
        elif e == "\n":
            pass
        else:
            out.append(e)
    return "".join(out)


_CS_WS = b" \t\r\n\f\x00"
_CS_DELIM = b"()<>[]{}/%"


def _cs_skip_ws(data, i):
    n = len(data)
    while i < n:
        c = data[i:i + 1]
        if c in _CS_WS:
            i += 1
        elif c == b"%":
            while i < n and data[i:i + 1] not in b"\r\n":
                i += 1
        else:
            break
    return i


def _cs_string(data, i):
    """Parse a literal string starting at '(' -> (bytes, next_i)."""
    n = len(data)
    j = i + 1
    depth = 1
    buf = bytearray()
    while j < n and depth:
        ch = data[j:j + 1]
        if ch == b"\\":
            nx = data[j + 1:j + 2]
            if nx in b"nrtbf":
                buf += {b"n": b"\n", b"r": b"\r", b"t": b"\t",
                        b"b": b"\b", b"f": b"\f"}[nx]
                j += 2
            elif nx.isdigit():
                k = 0
                while k < 3 and j + 1 + k < n and data[j + 1 + k:j + 2 + k].isdigit():
                    k += 1
                try:
                    buf.append(int(data[j + 1:j + 1 + k], 8) & 0xFF)
                except Exception:
                    pass
                j += 1 + k
            elif nx == b"\r":
                j += 3 if data[j + 2:j + 3] == b"\n" else 2
            elif nx == b"\n":
                j += 2
            else:
                buf += nx
                j += 2
            continue
        if ch == b"(":
            depth += 1
            buf += ch
            j += 1
            continue
        if ch == b")":
            depth -= 1
            j += 1
            if depth:
                buf += ch
            continue
        buf += ch
        j += 1
    return bytes(buf), j


def _cs_object(data, i):
    """Parse one content-stream object at i -> ((kind, value), next_i)."""
    i = _cs_skip_ws(data, i)
    n = len(data)
    if i >= n:
        return None, n
    c = data[i:i + 1]
    if c == b"(":
        s, j = _cs_string(data, i)
        return ("str", s), j
    if c == b"<":
        if data[i + 1:i + 2] == b"<":
            j = i + 2
            depth = 1
            while j < n and depth:
                if data[j:j + 2] == b"<<":
                    depth += 1
                    j += 2
                elif data[j:j + 2] == b">>":
                    depth -= 1
                    j += 2
                elif data[j:j + 1] == b"(":
                    _, j = _cs_string(data, j)
                elif data[j:j + 1] == b"<":
                    k = data.find(b">", j)
                    j = (k + 1) if k >= 0 else n
                else:
                    j += 1
            return ("dict", data[i:j]), j
        j = data.find(b">", i)
        if j < 0:
            j = n
        hx = b"".join(data[i + 1:j].split())
        if len(hx) % 2:
            hx += b"0"
        try:
            b = bytes.fromhex(hx.decode("ascii"))
        except Exception:
            b = b""
        return ("str", b), j + 1
    if c == b"[":
        j = i + 1
        arr = []
        while True:
            j = _cs_skip_ws(data, j)
            if j >= n:
                break
            if data[j:j + 1] == b"]":
                j += 1
                break
            v, j = _cs_object(data, j)
            if v is None:
                break
            arr.append(v)
        return ("arr", arr), j
    if c == b"/":
        j = i + 1
        while j < n and data[j:j + 1] not in _CS_WS + _CS_DELIM:
            j += 1
        return ("name", data[i + 1:j]), j
    j = i
    while j < n and data[j:j + 1] not in _CS_WS + _CS_DELIM:
        j += 1
    if j == i:
        return ("op", data[i:i + 1]), i + 1
    tok = data[i:j]
    try:
        return ("num", float(tok)), j
    except Exception:
        return ("op", tok), j


def _content_ops(data):
    """[(operator, operands)] of a content stream, in content order."""
    ops = []
    args = []
    i = 0
    while True:
        v, i = _cs_object(data, i)
        if v is None:
            break
        kind, val = v
        if kind == "op":
            ops.append((val, args))
            args = []
        else:
            args.append(v)
    return ops


def _actualtext_groups(doc, pg, trace):
    """[(first_glyph_ordinal, end_ordinal, declared_text)] in CONTENT order, or None.

    Ordinals count the page's glyphs in the order the content stream draws them.
    get_texttrace() reports one entry per glyph plus one extra entry per additional
    character a multi-character /ToUnicode mapping produced; the entries that START a
    glyph are the ones carrying a glyph id (>= 0).  Returns None if anything does not
    line up, and the caller then does nothing.
    """
    import re as _re
    try:
        raw = pg.read_contents()
    except Exception:
        return None
    if b"/ActualText" not in raw:
        return None
    two = {}
    try:
        for f in doc.get_page_fonts(pg.number):
            try:
                xo = doc.xref_object(f[0])
            except Exception:
                xo = ""
            two[f[4]] = "/Type0" in xo
    except Exception:
        pass
    try:
        ops = _content_ops(raw)
    except Exception:
        return None
    ordinal = 0
    cur_two = False
    stack = []
    groups = []
    for op, args in ops:
        if op == b"Tf":
            nm = None
            for k, v in args:
                if k == "name":
                    nm = v
            if nm is not None:
                cur_two = bool(two.get(nm, False))
        elif op in (b"Tj", b"'", b'"'):
            for k, v in args:
                if k == "str":
                    ordinal += (len(v) // 2) if cur_two else len(v)
        elif op == b"TJ":
            for k, v in args:
                if k == "arr":
                    for k2, v2 in v:
                        if k2 == "str":
                            ordinal += (len(v2) // 2) if cur_two else len(v2)
        elif op == b"BDC":
            txt = None
            if len(args) >= 2 and args[1][0] == "dict":
                dd = args[1][1]
                m = _re.search(rb"/ActualText\s*(<[^>]*>|\((?:[^()\\]|\\.)*\))", dd)
                if m:
                    tok = m.group(1)
                    if tok.startswith(b"<"):
                        hx = b"".join(tok[1:-1].split())
                        if len(hx) % 2:
                            hx += b"0"
                        try:
                            bs = bytes.fromhex(hx.decode("ascii"))
                        except Exception:
                            bs = b""
                    else:
                        bs, _j = _cs_string(tok, 0)
                    if bs[:2] == b"\xfe\xff":
                        txt = bs[2:].decode("utf-16-be", "replace")
                    elif len(bs) % 2 == 0:
                        txt = bs.decode("utf-16-be", "replace")
                    else:
                        txt = bs.decode("latin-1")
            stack.append((ordinal, txt))
        elif op == b"BMC":
            stack.append((ordinal, None))
        elif op == b"EMC":
            if stack:
                st, tx = stack.pop()
                if tx and ordinal > st:
                    groups.append((st, ordinal, tx))
    drawn = 0
    for sp in trace:
        for c in sp.get("chars", ()):
            if len(c) > 1 and c[1] != -1:
                drawn += 1
    if drawn != ordinal:
        return None
    return groups


def _trace_code_text(trace, groups):
    """(text, declared_chars): the page's characters from the trace with the
    declarations applied PER GLYPH (one declaration per group, not per glyph)."""
    at = {}
    declared = set()
    for a, b, t in groups:
        at[a] = t
        for k in range(a + 1, b):
            at[k] = ""
        declared.update(t)
    out = []
    ordn = 0
    prev_declared = False
    for sp in trace:
        for c in sp.get("chars", ()):
            u = c[0]
            gid = c[1] if len(c) > 1 else -1
            if gid == -1:
                if not prev_declared:
                    out.append(chr(u))
                continue
            if ordn in at:
                out.append(at[ordn])
                prev_declared = True
            else:
                out.append(chr(u))
                prev_declared = False
            ordn += 1
    return "".join(out), declared


def glyph_truth(path):
    """(text, stats) - the characters the pages DRAW, read from the glyphs.

    stats carries what the rebuild actually got to look at, because a source side that
    could not read a font must not look like a source side that read it and found
    nothing:
        glyphs          characters walked in page content
        declared        characters the declaration supplied (no truth available)
        from_glyphs     characters the Annex D table supplied INSTEAD of the declaration
        widget_glyphs   characters recovered from widget appearance streams
        undeclared_face faces with no table to decode through, by name
        unnameable      characters the font's own CMap maps to U+FFFD, which the source
                        side therefore reports as U+FFFD instead of the code number
    """
    import fitz
    stats = {"glyphs": 0, "declared": 0, "from_glyphs": 0, "widget_glyphs": 0,
             "undeclared_face": [], "structure_fallback": 0, "unnameable": 0,
             "annotation_glyphs": 0, "dup_chars": {}, "actualtext_glyphs": 0}
    d = fitz.open(path)
    pages = []
    try:
        for pg in d:
            pno = pg.number
            fonts = {}
            try:
                for f in d.get_page_fonts(pno):
                    fonts[f[4]] = f
            except Exception:
                pass
            # (resource name -> (basefont, encoding)) read from the dictionary itself.
            facts = {}
            # Codes this page's fonts answer U+FFFD for, keyed the same way, so a span
            # can be told that the letter it holds is a code number the font never named.
            unnamed_by = {}
            # Codes each of this page's faces NAMES in its own encoding, keyed the same way.
            named_by = {}
            for name, f in fonts.items():
                got = _font_facts(d, f[0])
                codes = _unnameable_codes(d, f[0])
                if codes:
                    unnamed_by[name] = codes
                    unnamed_by[got[0] or ""] = codes
                    unnamed_by[(got[0] or "").lstrip("/")] = codes
                    unnamed_by[re.sub(r"^[A-Z]{6}\+", "", (got[0] or "").lstrip("/"))] = codes
                # Keyed by the resource name AND by the base font, because a span's
                # "font" is whichever of the two the extractor decided to report, and a
                # lookup that knows only one of them silently finds no table at all -
                # which is how a rebuild like this one passes its own review and decodes
                # nothing.
                facts[name] = got
                base = got[0] or f[3] or ""
                facts[base] = got
                facts[base.lstrip("/")] = got
                facts[re.sub(r"^[A-Z]{6}\+", "", base.lstrip("/"))] = got
                # The font's own code -> glyph name, for the codes its CMap leaves unnamed.
                nm_map = _font_code_names(d, f[0])
                if nm_map:
                    named_by[name] = nm_map
                    named_by[base] = nm_map
                    named_by[base.lstrip("/")] = nm_map
                    named_by[re.sub(r"^[A-Z]{6}\+", "", base.lstrip("/"))] = nm_map
            buf = []
            # The declaration's own spans, with their boxes, so a glyph the CMap could not
            # name can still be matched to the character the declaration put there.
            raw_spans = []
            try:
                for _b in pg.get_text("rawdict",
                                      flags=fitz.TEXTFLAGS_TEXT & ~fitz.TEXT_MEDIABOX_CLIP)["blocks"]:
                    if _b.get("type") != 0:
                        continue
                    for _ln in _b.get("lines", ()):
                        for _sp in _ln.get("spans", ()):
                            raw_spans.append((_sp.get("bbox") or (0, 0, 0, 0),
                                              "".join(_c.get("c", "") for _c in _sp.get("chars", ()))))
            except Exception:
                raw_spans = []
            try:
                trace = pg.get_texttrace()
            except Exception:
                trace = []
            # THE CLIP FLAG IS THE SOURCE'S, NOT THE PAGE'S.
            #
            # get_text() with its default flags sets TEXT_MEDIABOX_CLIP, so a line the page
            # drew even slightly outside the media box is dropped from the source word list
            # while the writer faithfully emits it. Measured 21 Nov on
            # 411_nested_xobject_transforms: a rotated heading at y = -2.5..-16.4 survived
            # as the two stray characters "S" and "O", the source list collapsed to 20 words,
            # and a .txt whose 24 words are the same multiset scored 90.0 against a 99 bar.
            # With the flag off the source is word-for-word the .txt. Corpus blast radius,
            # measured over all 213: one document's verdict moves (411, FAIL -> PASS), one
            # document's source text gains 3 tokens with no verdict change
            # (12_stamp_across_page_break), and 211 documents are byte-identical.
            try:
                declared_page = pg.get_text(
                    flags=fitz.TEXTFLAGS_TEXT & ~fitz.TEXT_MEDIABOX_CLIP)
            except Exception:
                declared_page = ""
            # A CODE THE CMap COULD NOT NAME IS READ THROUGH THE FONT'S OWN ENCODING.
            #
            # Measured 06 Dec on the four eq-* documents: CMEX10's /ToUnicode is partial, so
            # the extractor reports U+FFFD for the codes that draw integral, summation,
            # radical and vextendsingle, while the declaration still holds the bare code as
            # a character ('Z' for 90, 'X' for 88, 'p' for 112) and the .txt holds the
            # character the page actually draws. The font names every one of them in its own
            # /Encoding array (`dup 90 /integraldisplay put`), and PDFBox - the writer -
            # resolves exactly that way, through the glyph NAME and the published list.
            #
            # The substitution is applied to the DECLARATION at the ordinal position of the
            # span, not through the cursor: a one-character key like 'p' matches a letter
            # further down the page, and the earlier attempt at that duplicated a line of
            # eq-inline-01. Ordinals are counted over non-whitespace characters, which is
            # the same order both readers walk, so the layout is untouched.
            try:
                _named_spans = []
                for span in trace:
                    _ch0 = span.get("chars", ())
                    _nm0 = named_by.get((span.get("font") or "").lstrip("/")) or {}
                    # THE FALLBACK IS NOT ALWAYS 0 OR U+FFFD. A code the CMap omits is
                    # printed as ITS OWN NUMBER, and for a glyph in the control range that
                    # number is a control character: eq-matrix-05 draws its determinant bars
                    # in SNOMHW+CMEX10, which names code 12 `vextendsingle` while /ToUnicode
                    # omits it, so the declaration holds chr(12). Measured 22 Dec: with this
                    # arm unable to see those spans, t07 failed 14 against 58 and t12 carried
                    # 46 surplus characters; with it, t07 passes and t12 falls to 2.
                    #
                    # Scoped to CONTROL characters on purpose. A printable character that
                    # happens to equal a code the face names is ordinary text, and widening
                    # the gate to every such code was measured WORSE (t07 source 419 -> 14 on
                    # this document): the substitution then fires on Latin faces whose code
                    # names something else. A control character cannot be ordinary text.
                    if not _nm0 or not any(
                            c[0] in (0, 0xFFFD)
                            or (c[0] and c[0] < 32 and c[0] in _nm0)
                            for c in _ch0):
                        continue
                    for _i0, (_rb, _rt) in enumerate(raw_spans):
                        if len(_rt) == len(_ch0) and all(
                                abs(a - b) <= 1.5 for a, b in
                                zip(_rb, span.get("bbox") or (0, 0, 0, 0))):
                            _named_spans.append((_i0, _nm0))
                            break
                if _named_spans:
                    declared_page, _n_named = _apply_named_codes(
                        declared_page, raw_spans, _named_spans)
                    stats["from_names"] = _n_named
            except Exception:
                pass
            # A CODE THE FONT ITSELF SAYS HAS NO UNICODE COMES BACK AS ITS OWN NUMBER.
            #
            # The extractor's last resort for a Type0/Identity-* font whose CMap answers
            # U+FFFD is to print the code as a character. For a ligature glyph that
            # invents a letter the page never drew - Effra's CIDs 0x123/0x124/0x126/0x127
            # are ff/fi/ffi/ffl and arrive as \u0123 \u0124 \u0126 \u0127, so "Office"
            # reads "O\u0123ce". Replacing them with U+FFFD, which is what the writer emits
            # for the same glyph, keeps the source side from asserting a word the page
            # does not contain.
            #
            # Length-preserving, so every newline and space the declaration put down stays
            # where it was. Applied only when the page's own glyph walk found exactly as
            # many drawn glyphs carrying that code as the text holds that character - a
            # count that disagrees leaves the page alone rather than guessing.
            # A SYMBOL APPEARANCE DRAWS A CHARACTER THE DECLARATION CANNOT NAME.
            #
            # get_text() paints every annotation's appearance into the page text, so a
            # checkbox tick arrives as the WinAnsi reading of its ZapfDingbats code. The
            # glyph walk never sees it (it is not page content), so the only honest thing
            # the source side can do is contribute nothing for it - the same rule the
            # glyph walk applies to a dingbat span.
            try:
                from collections import Counter as _Cnt
                _db = _Cnt()
                for _w in pg.widgets():
                    _x = _ap_selected_xref(d, _w.xref)
                    if _x is not None:
                        _db.update(_appearance_dingbat_chars(d, _x))
                for _ch, _n in _db.items():
                    if _ch and declared_page.count(_ch) >= _n:
                        declared_page = declared_page.replace(_ch, "", _n)
                        stats["dropped_symbol"] = stats.get("dropped_symbol", 0) + _n
            except Exception:
                pass
            if unnamed_by:
                unnameable = set()
                for s in unnamed_by.values():
                    unnameable |= s
                # The glyph walk gives (unicode, glyph id) per glyph, and for these faces
                # /CIDToGIDMap is /Identity, so the glyph id IS the code. Counted only
                # where the walk itself could not name the glyph (U+FFFD or nothing),
                # because that is the same admission the replacement makes.
                drawn = {}
                for span in trace:
                    for c in span.get("chars", ()):
                        u, gid = c[0], (c[1] if len(c) > 1 else None)
                        if gid in unnameable and (u == 0 or u == 0xFFFD):
                            drawn[gid] = drawn.get(gid, 0) + 1
                # A code the rule CAN name is replaced by the letters the page drew, not
                # by U+FFFD - the writer does the same, from the same glyph program, so the
                # two sides agree on "f"+"i" and the .txt can be read. A code it cannot
                # name keeps U+FFFD, which is the honest character for it.
                lig_by_gid = {}
                for _name, _f in fonts.items():
                    _codes = unnamed_by.get(_name)
                    if _codes:
                        for _c, _w in _ligature_map(d, _f[0], sorted(_codes)).items():
                            lig_by_gid.setdefault(_c, _w)
                for u, n in drawn.items():
                    ch = chr(u)
                    if declared_page.count(ch) == n:
                        declared_page = declared_page.replace(ch, lig_by_gid.get(u, "\ufffd"))
                        stats["unnameable"] += n
                        if u in lig_by_gid:
                            stats["ligature"] = stats.get("ligature", 0) + n
            # A CODE THE FONT'S CMap OMITS IS UNNAMED TOO, AND THE DECLARATION STILL ASSERTS IT.
            #
            # Measured 24 Dec on Prakashan_Print_Fidelity_Handbook: 72 drawn glyphs on pages
            # 1 and 8, 43 distinct codes in 14 Identity-H faces (Noto-Serif-Devanagari
            # 0x25B, Noto-Nastaliq-Urdu 0x3CC, ...), every one of them absent from its
            # font's /ToUnicode and answering U+FFFD to the glyph walk. The declaration
            # prints the CODE as a character - '\u025b' where the page drew a Devanagari
            # conjunct - and the writer, which also cannot name the glyph, emits nothing.
            # Charging the writer for those characters accuses it of losing text neither
            # side can name: t01 98.3, t03 421 against 390, t07 1169 against 1120.
            #
            # TWO ANSWERS, BOTH FROM THE PAGE, AND THEY ARE NOT THE SAME ANSWER.
            #
            #   * the glyph NAME still names a Unicode (uni0CBE, uni09C7, ...): the character
            #     IS recoverable, the writer really did lose it, and the source must keep
            #     asserting it - `_glyph_name_unicode` names it and the declaration takes
            #     that character. Measured 24 Dec: 6 of the 43 codes are named this way and
            #     3 of them are characters the .txt is missing (Kannada U+0CBE twice,
            #     Bengali U+09C7 once); removing those would silence a real loss.
            #   * the glyph name names nothing (glyph00603, glyph00xxx): no reader can name
            #     the glyph, so the character the declaration printed is the CODE, not text.
            #     It is removed from the source census.
            #
            # Scoped three ways, all read from the page: only a face that CARRIES a
            # /ToUnicode, only a glyph the walk itself could not name (U+FFFD or nothing),
            # and only a code its CMap does not name - so a code the font names is left to
            # `named_by` above and a U+FFFD code to the ligature arm. The count guard is the
            # one the arm above already uses: the declared count must equal the drawn count,
            # or exceed it for a character above ASCII (measured: '\u03cc' is drawn 13 times
            # by an Urdu omitted code and once as Greek text, declaration 14 - a multiset
            # census, so taking the walk's own 13 leaves the real one). An ASCII code whose
            # counts disagree is left alone: a digit the page also sets as text cannot be
            # told from the code.
            try:
                _cm_named = {}
                for _name, _f in fonts.items():
                    _cs = _cmap_named_codes(d, _f[0])
                    if _cs is None:
                        continue
                    _bf = _f[3] or ""
                    for _k in (_name, _bf, _bf.lstrip("/"),
                               re.sub(r"^[A-Z]{6}\+", "", _bf.lstrip("/"))):
                        _cm_named[_k] = (_cs, _f[0])
                _om_by_font = {}
                for span in trace:
                    _hit = _cm_named.get((span.get("font") or "").lstrip("/"))
                    if _hit is None:
                        continue
                    _cs, _fx = _hit
                    for c in span.get("chars", ()):
                        _u = c[0]
                        _gid = c[1] if len(c) > 1 else None
                        if _gid is not None and (_u == 0 or _u == 0xFFFD) and _gid not in _cs:
                            _d = _om_by_font.setdefault(_fx, {})
                            _d[_gid] = _d.get(_gid, 0) + 1
                for _fx, _om_drawn in _om_by_font.items():
                    _named = _glyph_name_unicode(d, _fx, set(_om_drawn))
                    for _code, _n in _om_drawn.items():
                        _ch = chr(_code)
                        _have = declared_page.count(_ch)
                        if _code in _named:
                            # the glyph names its character: assert it, and the writer's
                            # loss of it is charged as before
                            if _have != _n and not (ord(_ch) > 127 and _have > _n):
                                continue
                            declared_page = declared_page.replace(_ch, _named[_code], _n)
                            stats["omitted_named"] = stats.get("omitted_named", 0) + _n
                            continue
                        if _ch.isspace():
                            continue
                        if _have != _n and not (ord(_ch) > 127 and _have > _n):
                            continue
                        declared_page = declared_page.replace(_ch, "", _n)
                        stats["omitted_codes"] = stats.get("omitted_codes", 0) + _n
            except Exception:
                pass
            # THE LAYOUT IS THE DECLARATION'S; ONLY THE CHARACTERS ARE THE GLYPHS'.
            #
            # A span's declared text and its glyph-decoded text are the same length - one
            # character per glyph - so each span's text can be located in the page's own
            # text and replaced in place. That keeps every newline, every space and every
            # line break exactly as the declaration had them, which is what stops this
            # rebuild from moving t01: a reconstruction that re-derives the layout can
            # glue two spans and hand t01 a smaller document, and the difference then
            # reads as lost words. Substitution cannot do that. A span whose declared
            # characters cannot be located, or which carries an undefined character the
            # declaration omitted, is left alone and counted.
            out = []
            cursor = 0
            # A LINE DRAWN MORE THAN ONCE AT ONE PLACE IS ONE LINE.
            #
            # Faux bold is the page drawing the same text two or three times at the identical
            # bounding box - two fills and a stroke. get_text() counts every copy; a reader
            # sees one line, and the writer emits one. Measured 21 Nov on
            # 38_faux_bold_italic_synthesised: "PROJECT REPORT - CIVIL" sits at
            # (56.0, 99.5, 218.0, 112.5) three times, the .txt carries it once, and the
            # source's second copy was charged as 4 lost words - 98.0 against a 99 bar.
            # Keyed on the rounded bbox AND the text, so two different words at one place are
            # still two words.
            _seen_spans = set()
            for span in trace:
                base, enc = facts.get((span.get("font") or "").lstrip("/"), ("", ""))
                unnamed = unnamed_by.get((span.get("font") or "").lstrip("/"), ())
                table = _annex_d(base)
                # A DINGBAT CODE NAMES NOTHING. ZapfDingbats' glyph names are a1..a191,
                # they are not in the Adobe Glyph List, and the face carries no /ToUnicode
                # in the corpus's two users of it, so the declaration is the only thing
                # left and the declaration is a WinAnsi reading of a symbol code: code
                # 0x33 becomes the digit "3" for a glyph the page draws as a tick.
                # Falling back to chr(code) then makes the SOURCE claim a character the
                # page never drew, and charges the writer for every .txt that does not
                # carry it. Measured on 601_fillable_admission_form: the document's only
                # two "3" characters are two ticks, and no correct .txt can hold them -
                # see FINDINGS/29NOV-TXT-FIVE-FAILURES-ROOT-CAUSE.md section 3.
                # The rule is written on the FACE, not on a document: a span of a face
                # with no Annex D table contributes no character, whatever the code.
                dingbat = False
                if table is None and base:
                    face = re.sub(r"^[A-Z]{6}\+", "", base)
                    if re.search(r"dingbat", face, re.I):
                        dingbat = True
                        if face not in stats["undeclared_face"]:
                            stats["undeclared_face"].append(face)
                chars = span.get("chars", ())
                stats["glyphs"] += len(chars)
                stext = "".join(chr(c[0]) for c in chars if c[0])
                # A GLYPH THE CMap COULD NOT NAME IS READ THROUGH THE FONT'S OWN ENCODING.
                #
                # The trace answers U+FFFD for these codes, so `stext` matches nothing in
                # the declaration and the span is skipped. The declaration still holds the
                # bare code as a character, the font's /Encoding still names that code, and
                # the published glyph list still resolves the name - so take the declared
                # text as the key and let the name decide the character. Measured on the
                # four eq-* documents: 'Z'/'X'/'p' are codes 90/88/112, named
                # integraldisplay/summationdisplay/radicalbig.
                _names = named_by.get((span.get("font") or "").lstrip("/")) or {}

                if not stext or len(stext) != len(chars):
                    # An undefined character in the span: its declared text is not the
                    # same length as its glyphs, so there is nothing to align against.
                    stats["declared"] += len(chars)
                    continue
                # Forward only. A document that draws a line twice - faux bold is
                # exactly that - has the same span text more than once, and a search
                # that falls back to offset 0 finds the FIRST copy again, appends the
                # decoded text ahead of the cursor and duplicates the line. A span that
                # is not ahead of the cursor is left as the declaration had it.
                _key = (tuple(round(v, 1) for v in span.get("bbox", (0, 0, 0, 0))), stext)
                if _key in _seen_spans:
                    # Skip this copy the same way the forward-only search skips a repeat:
                    # advance past the declaration's own next occurrence and append nothing.
                    _i2 = declared_page.find(stext, cursor)
                    if _i2 >= 0:
                        out.append(declared_page[cursor:_i2])
                        cursor = _i2 + len(stext)
                    stats["dup_spans"] = stats.get("dup_spans", 0) + 1
                    continue
                _seen_spans.add(_key)
                idx = declared_page.find(stext, cursor)
                if idx < 0:
                    stats["declared"] += len(chars)
                    continue
                decoded = []
                for ch in chars:
                    ucs = ch[0]
                    d_ch = chr(ucs) if ucs else ""
                    if dingbat:
                        # No Annex D entry for this face: the code names nothing, so the
                        # source contributes nothing rather than the declaration's guess.
                        stats["dropped_symbol"] = stats.get("dropped_symbol", 0) + 1
                        continue
                    got = d_ch
                    if table is not None:
                        code = _single_byte_code(d_ch, enc)
                        if code is not None and table[code]:
                            got = chr(table[code])
                    if got == d_ch and d_ch:
                        # A CODE THE CMap DID NOT MAP IS READ THROUGH THE GLYPH'S NAME.
                        # See _font_code_names: a Latin face resolves to itself, so this
                        # fires only where the declaration and the font disagree.
                        _nm = (named_by.get((span.get("font") or "").lstrip("/")) or {}).get(ucs)
                        if _nm:
                            _u = _glyph_names().get(_nm)
                            if _u and _u != ucs:
                                got = chr(_u)
                                stats["from_names"] = stats.get("from_names", 0) + 1
                    decoded.append(got)
                out.append(declared_page[cursor:idx])
                out.append("".join(decoded))
                stats["from_glyphs"] += sum(1 for a, b in zip(decoded, stext) if a != b)
                stats["declared"] += sum(1 for a, b in zip(decoded, stext) if a == b)
                cursor = idx + len(stext)
            out.append(declared_page[cursor:])
            walked = "".join(out)
            # A CHARACTER DRAWN TWICE AT ONE POINT IS ONE CHARACTER.
            #
            # The span dedupe above is keyed on the WHOLE SPAN, so it catches faux bold - a
            # line drawn two or three times - and cannot see a page that draws a single glyph
            # twice INSIDE one span. These documents do exactly that: script-devanagari-
            # heavy-08 draws every \u092f twice at one x (300.10, width 0), script-kannada-05
            # doubles \u0cbe 37 times, script-gujarati-04 doubles \u0ab8 nine times, script-
            # telugu-03 doubles \u0c3e and \u0c42 five times each. Both copies sit on one
            # point, so a reader sees ONE character and the writer emits one - PdfToWord.
            # dedupe() drops the second at DUPLICATE_TOL 0.5. The source side kept both, and
            # the .txt was charged for the character it correctly did not duplicate: a deficit
            # of 38 on devanagari (82.2), 9 on gujarati (90.3), 10 on telugu (91.1), each of
            # them enough to stop t01's cap and charge every boundary disagreement as a word.
            #
            # Counted here and subtracted from t01's SOURCE CENSUS, not from the word list:
            # the word list is the layout's and stays as it is, and a smaller source census
            # can only let the cap fire more often, which can only LOWER a lost count. No
            # document can be charged more by this rule.
            try:
                # ONE PASS BUILDS THE RECORDS THE THREE RULES READ. They were two nested loops
                # before, and the third rule below needs the WHOLE PAGE at once - its twin may
                # sit in another span and another PyMuPDF "line" that shares a baseline.
                _recs = []          # (index, char, x, y, width, span_index)
                _spans = []
                for _b in pg.get_text("rawdict").get("blocks", ()):
                    for _l in _b.get("lines", ()):
                        for _s in _l.get("spans", ()):
                            _spans.append(_s.get("bbox") or (0, 0, 0, 0))
                            _sid = len(_spans) - 1
                            for _c in _s.get("chars", ()):
                                _ch = _c.get("c")
                                if not _ch:
                                    continue
                                _bb = _c.get("bbox") or (0, 0, 0, 0)
                                _recs.append((len(_recs), _ch, _c["origin"][0],
                                              _c["origin"][1], _bb[2] - _bb[0], _sid))
                _counted = set()
                # (1) TWO COPIES OF ONE CHARACTER AT ONE POINT ARE ONE CHARACTER.
                _prev = None
                for _gi, _ch, _x, _y, _w, _sid in _recs:
                    if (_prev is not None and _ch == _prev[1] and _sid == _prev[0]
                            and abs(_x - _prev[2]) < DUP_TOL
                            and abs(_y - _prev[3]) < DUP_TOL):
                        _d = stats["dup_chars"]
                        _d[_ch] = _d.get(_ch, 0) + 1
                        _counted.add(_gi)
                    else:
                        _prev = (_sid, _ch, _x, _y)
                # (2) A ZERO-ADVANCE GLYPH BESIDE ITS OWN TWIN IS ONE CHARACTER TOO.
                #
                # Rule (1) cannot see this shape, because the two copies sit at DIFFERENT
                # origins: the first advances the pen by nothing and the second carries the
                # ink. Measured 23 Dec on script-bengali-02, page 1: U+099B at x=424.70 with
                # bbox 424.70-424.70 (width 0) and again at x=428.99 with width 5.86. The
                # rendered page draws ONE U+099B - the crop was rendered at 12x and looked at -
                # and the .txt carries one, which is why t01 read 96.3 and t07 read 733
                # against 728 for a .txt that lost nothing.
                #
                # THE TWIN IS SOUGHT ON THE WHOLE PAGE, NOT IN ONE SPAN. Measured 23 Dec on
                # script-tamil-01: the phantom U+0B95 sits at (418.60, 348.90) with width 0.000
                # in block 9 line 2 span 0, and its inked twin at (428.29, 348.90) with width
                # 9.394 is in block 9 line 3 span 0 - the same baseline, a different PyMuPDF
                # line, because the line was split. A same-span rule found nothing there.
                #
                # TWO GUARDS KEEP IT FROM HIDING A GENUINE LOSS. Either the inked twin sits
                # BESIDE the phantom inside its own span (bengali, kannada, malayalam), or the
                # phantom sits at its span's TRAILING EDGE - so it adds no extent to the line,
                # the signature of an /ActualText substitution landing at the group's first
                # origin rather than of a drawn glyph - and the twin is anywhere on the SAME
                # BASELINE (tamil, where the line was split across two PyMuPDF lines).
                #
                # MEASURED 23 DEC: the trailing-edge test alone broke the three documents the
                # span-adjacency test had already cleared, because their phantoms sit in the
                # MIDDLE of a span (bengali U+099B at x=424.70 inside a span 312.3-533.0).
                # Both shapes are real and neither is a substitute for the other, so both are
                # accepted. In both, an identical character carrying a real advance must exist;
                # a character the page never gives a real advance - every combining mark in
                # these faces - has no inked twin and is never subtracted.
                _inked = {(_ch, round(_y, 1)) for _gi, _ch, _x, _y, _w, _sid in _recs
                          if _w > ZERO_ADV_TOL}
                _order = {}
                for _gi, _ch, _x, _y, _w, _sid in _recs:
                    _order.setdefault(_sid, []).append(_gi)
                for _gi, _ch, _x, _y, _w, _sid in _recs:
                    if _gi in _counted or _w > ZERO_ADV_TOL:
                        continue
                    _tw = False
                    _sib = _order.get(_sid, ())
                    _pos = _sib.index(_gi)
                    for _k in (_pos - 1, _pos + 1):
                        if not (0 <= _k < len(_sib)):
                            continue
                        _r2 = _recs[_sib[_k]]
                        if _r2[1] == _ch and _r2[4] > ZERO_ADV_TOL:
                            _tw = True
                    if not _tw and (_spans[_sid][2] - _x) <= ZERO_ADV_TOL \
                            and (_ch, round(_y, 1)) in _inked:
                        _tw = True
                    if _tw:
                        _d = stats["dup_chars"]
                        _d[_ch] = _d.get(_ch, 0) + 1
                        _counted.add(_gi)
                # (3) TEXT MODE REPORTING MORE OF A CHARACTER THAN THE PAGE DRAWS.
                #
                # A THIRD shape, and the one that made script-tamil-01 read 2 characters
                # short with no zero-advance record anywhere. The content stream wraps a
                # two-glyph Tamil cluster in `/Span <</ActualText <FEFF0BAE>>> BDC ... EMC`,
                # naming the cluster's BASE character; PyMuPDF emits that name in addition to
                # the glyph that carries it, so the extracted text holds U+0BAE twice where
                # the rawdict holds it once. Measured on that page: Counter(get_text()) minus
                # Counter(rawdict chars) = {'U+0BAE': 1}, and the rendered crop at 30x shows
                # ONE U+0BAE in 'மொத்தம்'.
                #
                # `walked` is the text this function BUILT FROM rawdict, so the excess here is
                # exactly what text mode added on top of the drawn glyphs - not a decoding
                # difference, which would move a character rather than add one. Only the
                # positive direction is taken: text mode never having FEWER characters than
                # rawdict is what makes this safe.
                from collections import Counter as _Counter
                _drawn = _Counter(r[1] for r in _recs if not r[1].isspace())
                for _ch, _n in (_Counter(c for c in walked if not c.isspace())
                                - _drawn).items():
                    if _n > 0:
                        _d = stats["dup_chars"]
                        _d[_ch] = _d.get(_ch, 0) + _n
            except Exception:
                pass
            # (4) A GLYPH AN /ActualText SUBSTITUTION SWALLOWED IS STILL A DRAWN GLYPH.
            #
            # Measured 24-26 Dec on script-telugu-03: the page declares
            # /Span<</ActualText<FEFF0C4D0C32>>> around a glyph with no /ToUnicode entry
            # (code 0x51), PyMuPDF places the declaration at 267.49 where it collides with
            # the real glyph at 267.5, and its dedupe drops one of the two. The census reads
            # the word 5 characters where the page draws 6 and the .txt carries 6, so
            # t12_word_invention charges the writer for a character the page declares.
            # get_texttrace() still holds the real glyph (gid 40, a real advance); the fix
            # is to INSERT only the declared character the census lacks - never to rebuild
            # the census from the trace, which moves 7 of the 8 /ActualText documents
            # (measured) for no verdict gain. Gated three ways: no /ActualText in the
            # content stream -> return; content-stream code count != trace glyph count ->
            # no-op; only characters a declaration itself supplies may be inserted.
            try:
                _groups = _actualtext_groups(d, pg, trace)
                if _groups:
                    _tt, _declared = _trace_code_text(trace, _groups)
                    _w_ns = [c for c in walked if not c.isspace()]
                    _t_ns = [c for c in _tt if not c.isspace()]
                    if _t_ns != _w_ns:
                        import difflib
                        _wpos = [i for i, c in enumerate(walked) if not c.isspace()]
                        _sm = difflib.SequenceMatcher(None, _w_ns, _t_ns, autojunk=False)
                        _add = []
                        for _op, _i1, _i2, _j1, _j2 in _sm.get_opcodes():
                            if _op not in ("insert", "replace"):
                                continue
                            _extra = _t_ns[_j1 + (_i2 - _i1):_j2]
                            if not _extra:
                                continue
                            if not all(c in _declared for c in _extra):
                                continue
                            _at = (_wpos[_i1 - 1] + 1) if _i1 > 0 else 0
                            _add.append((_at, "".join(_extra)))
                        for _at, _txt in sorted(_add, reverse=True):
                            walked = walked[:_at] + _txt + walked[_at:]
                            stats["actualtext_glyphs"] = \
                                stats.get("actualtext_glyphs", 0) + len(_txt)
            except Exception:
                pass
            # Widget appearance streams: the filled values get_text() never reads.
            try:
                widgets = list(pg.widgets())
            except Exception:
                widgets = []
            for w in widgets:
                t = _ap_stream_text(d, w.xref)
                # A WIDGET'S APPEARANCE IS READ ONLY WHEN THE PAGE DID NOT ALREADY DRAW IT.
                #
                # The page's own content stream draws the value a reader sees; a widget's
                # /AP /N draws it a second time for the reader that paints the field. Adding
                # both counts one word twice, and t01 then reports it as LOST from a .txt that
                # carries it - the .txt can hold a word once. Measured on
                # 601_fillable_admission_form, 21 Nov: the page draws "General" at
                # (258.0, 244.9) and one widget's appearance stream draws it again, so
                # glyph_truth() carried it twice and the .txt's single copy read as a lost
                # word - 82 of 83 = 98.8% against a 99% threshold, on a document that loses
                # nothing. With the guard the same .txt scores 100.0.
                if t.strip() and t.strip() not in walked:
                    stats["widget_glyphs"] += len(t)
                    walked += "\n" + t
            # AN ANNOTATION THAT PRINTS IS PART OF THE PAGE, AND get_text() CANNOT SEE IT.
            #
            # Measured 24 Nov on 600_reviewed_invoice_with_annotations: t12 reported 21
            # invented words and every one was drawn on the page by an annotation whose
            # appearance is not in the content stream. A FreeText note ("Checked against
            # PO 4471. Quantity on line 3 raised from 20 to 25") and a Stamp ("Approved")
            # both print - a reader holding the page sees them - and the .txt transcribed
            # them correctly. They were missing from the SOURCE, so the writer was
            # condemned for being right.
            #
            # ONLY THE PRINTING TYPES ARE ADDED. /Text (a sticky note) and the markup
            # types (Highlight, Underline, StrikeOut) draw no text: their /Contents is a
            # comment, and a .txt carrying it describes something the document does not
            # show. Those stay out, so the 7 words a sticky note contributes on 600 stay
            # invented - the true answer for that document until TxtWriter stops emitting
            # comment bodies.
            #
            # The same guard as the widget block above, and for the same reason: a page
            # that already drew the text must not have it counted twice. A page with no
            # printing annotation is byte-identical, so no document without one moves.
            try:
                _ann = []
                for _a in (pg.annots() or []):
                    _ty = _a.type[0] if isinstance(_a.type, tuple) else _a.type
                    if _ty not in (2, 13):        # 2 = FreeText, 13 = Stamp
                        continue
                    _t = (_a.info or {}).get("content") or ""
                    _t = _t.strip()
                    if _t and _t not in walked and _t not in _ann:
                        _ann.append(_t)
                for _t in _ann:
                    stats["annotation_glyphs"] = stats.get("annotation_glyphs", 0) + len(_t)
                    walked += "\n" + _t
            except Exception:
                pass
            pages.append(walked)
    finally:
        d.close()
    return "\n".join(pages), stats


def _src_text(path):
    """The source text, from glyph truth.

    Order here is content order, not reading order. Every consumer of this string asks a
    multiset question - which words, which characters, how many of each - and none of
    them asks where a word sat, so re-sorting it would buy nothing and cost the one
    property this rebuild exists for: that the characters are the ones drawn.
    """
    return glyph_truth(path)[0]


def _drawn_mark_budget(src_pdf):
    """How many small stroked marks the page DREW inside a checkbox - the tick budget for t12.

    A ticked checkbox is not text: the page strokes a 6..12 pt near-square and, inside it, one
    or more short stroke-like marks (short/long <= 0.75, stroked, <= 6 pt). Those marks are
    characters the .txt carries and the text layer never will, because the page drew them as
    paths. This counts them so t12 can forgive exactly the surplus it cannot otherwise explain.

    It can only ever LOWER an invented count, and only by a surplus of a tick glyph, so it cannot
    fail a document the character count passes. Measured 5 Dec: 391_survey_questionnaire_grid has
    8 ticked boxes with 2 marks each (16 marks, budget 16, needs 8); 318_court_summons_form has
    one (budget 1, needs 1). Every other document in the corpus draws none, so its budget is 0
    and t12 is unchanged.
    """
    try:
        import fitz
        d = fitz.open(src_pdf)
    except Exception:
        return 0
    total = 0
    try:
        for pg in d:
            dr = pg.get_drawings()
            squares = []
            for x in dr:
                r = x["rect"]
                if 6 <= r.width <= 12 and 6 <= r.height <= 12 and abs(r.width - r.height) <= 3:
                    squares.append(r)
            for r in squares:
                for m in dr:
                    mr = m["rect"]
                    if mr.width <= 0 or mr.height <= 0:
                        continue
                    if mr.width > 6 or mr.height > 6:
                        continue
                    long_s, short_s = max(mr.width, mr.height), min(mr.width, mr.height)
                    if short_s / long_s > 0.75:
                        continue
                    if not m.get("type", "").startswith("s"):
                        continue
                    mx, my = mr.x0 + mr.width / 2, mr.y0 + mr.height / 2
                    if r.x0 - 2 <= mx <= r.x1 + 2 and r.y0 - 2 <= my <= r.y1 + 2:
                        total += 1
    except Exception:
        return total
    return total


def _src_runs(path):
    """(x, y, text) for every non-empty span, in page order.

    x IS THE FIRST INKED GLYPH'S X, NOT THE SPAN'S LEFT EDGE.

    A page can encode a line's indentation INSIDE its text run: the run begins with
    spaces, the bbox left edge is the first SPACE's x, and the first character a reader
    sees is several characters further right. Measured 27 Nov on
    74_balance_sheet_indented_subitems: PyMuPDF reports every one of its subitem rows at
    bbox x0 = 56.00, and the text itself is

        '        (a)  Share capital'      ink at 73.40
        '                 General reserve'  ink at 92.98

    while the .txt pads those rows to columns 14 and 18 - exactly what the ink says at
    charW 5.06, and exactly what the model's own table cellX records (73.4 / 92.98 with
    colX[0] = 56.0). The check paired (56.0, 14) and (56.0, 18) with a ruler fitted on
    x = 56.0 -> 11, called the document 80 % and failed it for a fault that is in the
    reader, not in the .txt. Measured with the ink x: 96.3 % on the same 50 pairs.

    Only on upright left-to-right lines. A right-to-left or rotated run has no "first
    glyph on the left" to read - its ink starts on the right - and applying the ink x
    there newly failed four documents when it was measured blindly.
    """
    import fitz
    d = fitz.open(path)
    runs = []
    for pg in d:
        # rawdict, because the per-character boxes are the only place the ink's x lives;
        # "dict" carries the span's bbox and nothing finer.
        for blk in pg.get_text("rawdict")["blocks"]:
            if blk.get("type") != 0:
                continue
            for ln in blk.get("lines", []):
                ltr = tuple(ln.get("dir", (1, 0))) == (1, 0)
                for sp in ln.get("spans", []):
                    chars = sp.get("chars") or []
                    t = "".join(ch.get("c", "") for ch in chars)
                    if not t:
                        t = sp.get("text", "")
                    if not t.strip():
                        continue
                    x = sp["bbox"][0]
                    # THE CORRECTION IS FOR AN INDENT, NOT FOR A WORD SPACE, AND NEVER FOR RTL.
                    # A one- or two-space lead is how the extractor separates words and its x
                    # is already right; an indent is eight spaces or more.
                    # MEASURED 27 Nov, full corpus, three thresholds, same paired A/B
                    # (HEAD verify_txt vs this one, same .txt, same process):
                    #   lead >= 2  rejected, not measured to completion - the earlier claim
                    #   lead >= 4  clears the same 3 documents, but moves
                    #              383_api_docs_page t02 100 -> 96 and
                    #              392_statistical_console_output t02 100 -> 90 (exactly on the
                    #              90 threshold - a margin of nothing).
                    #   lead >= 8  clears the same 3, 383 untouched at 100, 392 100 -> 95.
                    # 74_balance_sheet's indents are 8 and 17 spaces and 77_arabic's is the
                    # t01 arm, not this one, so 8 costs no document it clears.
                    # And a run that holds Arabic or Hebrew has no "leftmost ink" to read:
                    # its string order is visual, so the first non-space character is not the
                    # one the reader starts at. Measured: applied blindly, 77_arabic_rtl_document
                    # went t02 97 -> 46 and t08 27/27 -> 4/27 - the fix charged the document it
                    # was least entitled to judge.
                    _lead = len(t) - len(t.lstrip(" "))
                    if ltr and _lead >= 8 and not _RTL_CHARS.search(t):
                        for ch in chars:
                            if ch.get("c", " ").strip():
                                x = ch["bbox"][0]
                                break
                    runs.append((x, sp["bbox"][1], t))
    d.close()
    return runs


def _src_row_count(pages):
    """How many ROWS the page drew - the object the .txt writes one line each.

    A row is the set of lines drawn on ONE baseline: a table's cells, an invoice's label
    and its amount, a running foot and its page number. TxtWriter writes one line per ROW
    (appendTable and appendPara both join a baseline), so the row is what a .txt is judged
    against.

    This used to be _src_line_count, which counted DRAWN SEGMENTS - "eight cells drawn
    across one baseline are eight lines here and eight lines in the .txt". That was true of
    the old one-cell-per-line format and it is false of the row format: a faithful .txt now
    writes 8 cells as 1 line, and a segment count would read it as 8x too few. The fault
    this check exists for is unchanged - twenty rows glued onto one line still collapses
    the ratio, because twenty ROWS become one line.

    The tolerance mirrors TxtWriter.ROW_TOL: half the line's own size. A row's cells share
    one baseline, and a list's "1." and its text are one row drawn 1.06 pt apart.
    """
    n = 0
    for pg in pages:
        cur = None
        cur_size = 0.0
        for ln in sorted(pg["lines"], key=lambda l: (l["by"], l["x"])):
            tol = max(0.5 * max(cur_size, ln.get("size") or 0.0), 0.5)
            if cur is None or abs(ln["by"] - cur) > tol:
                n += 1
                cur = ln["by"]
                cur_size = ln.get("size") or 0.0
            else:
                cur_size = max(cur_size, ln.get("size") or 0.0)
    return n


def _src_line_count(path):
    """How many text lines (DRAWN SEGMENTS) the page drew. Not what t04 compares any more:
    see _src_row_count, which is the object the row format writes."""
    import fitz
    d = fitz.open(path)
    n = 0
    for pg in d:
        for blk in pg.get_text("dict")["blocks"]:
            if blk.get("type") != 0:
                continue
            for ln in blk.get("lines", []):
                if "".join(sp.get("text", "") for sp in ln.get("spans", [])).strip():
                    n += 1
    d.close()
    return n


def _src_pages(path):
    """One record per page: its drawn lines, in order, with x and the page's height.

    This is the source model the four structure checks share - line order, furniture,
    page completeness and page breaks all ask a question of "which page, which line,
    where". Building it once is also what stops the four of them from disagreeing about
    what a page is.
    """
    import fitz
    d = fitz.open(path)
    pages = []
    for pg in d:
        # The same glyph substitution the text side gets, applied to the drawn lines.
        # Without it a page whose Symbol face is declared as WinAnsi has line text "a b g"
        # while the .txt correctly carries alpha beta gamma, and every structure check
        # then reports the page as missing from a .txt that transcribed it perfectly. The
        # rebuild has to reach the line model too, or it only moves half the source side.
        subs = []
        try:
            fonts = {f[4]: f for f in d.get_page_fonts(pg.number)}
            facts = {}
            for name, f in fonts.items():
                got = _font_facts(d, f[0])
                facts[name] = got
                base = got[0] or f[3] or ""
                facts[base] = got
                facts[base.lstrip("/")] = got
                facts[re.sub(r"^[A-Z]{6}\+", "", base.lstrip("/"))] = got
            for span in pg.get_texttrace():
                base, enc = facts.get((span.get("font") or "").lstrip("/"), ("", ""))
                table = _annex_d(base)
                chars = span.get("chars", ())
                stext = "".join(chr(c[0]) for c in chars if c[0])
                if table is None or not stext or len(stext) != len(chars):
                    continue
                dec = []
                for ch in chars:
                    d_ch = chr(ch[0]) if ch[0] else ""
                    got = d_ch
                    code = _single_byte_code(d_ch, enc)
                    if code is not None and table[code]:
                        got = chr(table[code])
                    dec.append(got)
                dec = "".join(dec)
                if dec != stext:
                    subs.append((stext, dec))
        except Exception:
            subs = []
        lines = []
        # THE CELL'S INK X, THE SAME QUANTITY _src_runs() ALREADY REPORTS.
        # _src_pages used the bbox left edge, which for a cell whose text run begins with
        # spaces is the FIRST SPACE's x, not the first glyph a reader sees. _src_runs has
        # corrected that since 27 Nov and documented why on 74_balance_sheet_indented_subitems
        # ('        (a)  Share capital' reports bbox x0 = 56.0 and ink x = 73.4 while the .txt
        # pads the row to column 14). A t02 that pairs against CELLS therefore has to read the
        # cell's x the same way, or it measures a different quantity on the two sides. Measured
        # 5 Dec: without this line, pairing cells instead of runs fails 74_balance_sheet at
        # 88 %; with it the same document reads 100 % on the same 42 pairs.
        _raw = []
        try:
            for _blk in pg.get_text("rawdict")["blocks"]:
                if _blk.get("type") != 0:
                    continue
                for _ln in _blk.get("lines", []):
                    _ch = []
                    for _sp in _ln.get("spans", []):
                        _ch.extend(_sp.get("chars") or [])
                    _rt = "".join(c.get("c", "") for c in _ch)
                    if _rt.strip():
                        _raw.append((_rt, _ln, _ch))
        except Exception:
            _raw = []
        _di = 0
        for blk in pg.get_text("dict")["blocks"]:
            if blk.get("type") != 0:
                continue
            for ln in blk.get("lines", []):
                t = "".join(sp.get("text", "") for sp in ln.get("spans", []))
                if not t.strip():
                    continue
                x0, y0, x1, y1 = ln["bbox"]
                # Same condition, same threshold, same exclusions as _src_runs().
                if _raw and _di < len(_raw):
                    _rt, _rln, _ch = _raw[_di]
                    _lead = len(_rt) - len(_rt.lstrip(" "))
                    if (tuple(_rln.get("dir", (1, 0))) == (1, 0) and _lead >= 8
                            and not _RTL_CHARS.search(_rt)):
                        for _c in _ch:
                            if _c.get("c", " ").strip():
                                x0 = _c["bbox"][0]
                                break
                _di += 1
                for _a, _b in subs:
                    if _a in t:
                        t = t.replace(_a, _b)
                # THE BASELINE, BECAUSE THE BBOX TOP IS NOT A VERTICAL POSITION.
                # Measured 26 Nov on 39_small_caps_letter_spacing: the page draws its title
                # twice on ONE baseline - a 1 pt white invisible duplicate at y0 = 65.11 and
                # the 15 pt letter-spaced one at y0 = 52.64. The bbox top of a 15 pt caps line
                # sits 12.5 pt above a 1 pt line that shares its baseline, so keying on it
                # invents a top-to-bottom relation between two pieces of one visual line and
                # the check reported 21 of 22 in order. Keyed on the baseline the same
                # predicate reports 22 of 22, with no other change.
                _by = y0
                if ln.get("spans"):
                    _org = [sp["origin"][1] for sp in ln["spans"] if "origin" in sp]
                    if _org:
                        _by = max(_org)
                lines.append({"text": t.strip(), "x": x0, "y": y0, "by": _by,
                              "right": x1, "size": ln["spans"][0]["size"]
                              if ln.get("spans") else 10.0,
                              # A line drawn on a slanted or vertical baseline has no
                              # reading order to preserve: its "next line down" is a
                              # different place on the page. The order checks skip it
                              # rather than assert an order the page never had.
                              "upright": tuple(ln.get("dir", (1, 0))) == (1, 0)})
        # ---- AN ANNOTATION THAT PRINTS IS PART OF THE PAGE ------------------
        # Measured 24 Nov on 600_reviewed_invoice_with_annotations: t12 reported 21
        # invented words, and every one of them was drawn on the page by an annotation
        # that this reader could not see. get_text("dict") returns the page's content
        # stream and NOTHING from an annotation's appearance, so a FreeText note
        # ("Checked against PO 4471. Quantity on line 3 raised from 20 to 25") and a
        # Stamp ("Approved") were both invisible here and present in the .txt - which
        # transcribed them correctly, because a reader holding the printed page sees
        # them.
        #
        # ONLY THE TYPES THAT PRINT ARE ADDED. /Text (a sticky note) and the markup
        # types (Highlight, Underline, StrikeOut) draw no text on the page: their
        # /Contents is a comment, and a .txt that carries it describes something the
        # document does not show. Adding those here would bless the writer's mistake
        # instead of finding it, so they stay out and the 7 words they contribute on
        # 600 stay invented - which is the true answer for that document until
        # TxtWriter stops emitting comment bodies.
        #
        # A page with no printing annotation is left byte-identical, so no document
        # without one can move.
        try:
            _extra = []
            for _an in (pg.annots() or []):
                _ty = _an.type[0] if isinstance(_an.type, tuple) else _an.type
                if _ty not in (2, 13):          # 2 = FreeText, 13 = Stamp
                    continue
                _txt = (_an.info or {}).get("content") or ""
                if not _txt.strip():
                    continue
                _r = _an.rect
                # "by" IS THE BASELINE, AND EVERY CONTENT-STREAM LINE HAS ONE. A FreeText/Stamp
                # note has no baseline in the content stream - its rect is all there is - so the
                # rect top stands in for it. Without the key, _src_row_count() (added in
                # b8447c4a) and the t13 sort read l["by"] and raise KeyError, which exits 2 and
                # publishes the document as "error:rc2" instead of scoring it. Measured 5 Dec:
                # 600_reviewed_invoice_with_annotations went 8,8,0,4,- -> error:rc2 on the first
                # rescore after b8447c4a, and back to 8,8,0,4,- with this key present.
                # "ann" marks a printing annotation: it is part of the page's TEXT (t01, t09,
                # t12 all need it) but it is not a drawn CELL. Its rect is all the page offers
                # for a position, and the writer does not place its text at that position, so
                # t02 must not pair against it. Measured 5 Dec: without this flag the cell
                # pairing takes 600_reviewed_invoice_with_annotations from 48/100 % to 50/98 %
                # - two new pairs, one of them the annotation's rect x against the .txt column 0.
                _extra.append({"text": _txt.strip(), "x": _r.x0, "y": _r.y0, "by": _r.y0,
                               "right": _r.x1, "size": 10.0, "upright": True, "ann": True})
            if _extra:
                lines.extend(_extra)
                lines.sort(key=lambda _l: _l["y"])
        except Exception:
            pass
        pages.append({"number": pg.number, "height": pg.rect.height,
                      "width": pg.rect.width, "lines": lines})
    d.close()
    return pages


def _txt_lines(path):
    # THE SEPARATOR LINE IS KEPT. TxtWriter writes "\f\n" on its own line at every page boundary
    # (TxtWriter.java:86), and `l.strip()` is empty for a line that holds only U+000C because the
    # form feed is whitespace to Python - so every .txt was read as ONE segment whatever its page
    # count, and every check that reasons about pages or page furniture was measuring a document
    # that does not exist. Measured 27 Nov 2026: t09's band arm read 0 of 29 for exactly this.
    with open(path, encoding="utf-8", errors="replace") as f:
        return [l.rstrip("\n") for l in f if l.strip() or "\f" in l]


def _txt_bytes(path):
    """(bytes, strict decode error or "") - what the reader above threw away.

    _txt_lines decodes with errors="replace" and is left exactly as it was, because
    every number t01-t05 has ever reported came through it and changing the reader
    would move those numbers without the engine changing. This is the same file read
    again, strictly, for the one check that asks whether the bytes were readable.
    """
    with open(path, "rb") as f:
        raw = f.read()
    try:
        raw.decode("utf-8")
        return raw, ""
    except UnicodeDecodeError as e:
        return raw, "%s at byte %d" % (e.reason, e.start)


def _column(line):
    return len(line) - len(line.lstrip(" "))


def _ruler(runs, lines):
    """Characters per point, fitted from the (x, column) pairs themselves.

    t02 calibrates the ruler and t08 needs the same one: line order is a question about
    (text, column) pairs, and a column is only comparable between the two sides if both
    are read with the same ruler. Returns None when there is nothing to fit.
    """
    # A TEXT THAT SITS AT ONE COLUMN IS SAFE TO REUSE AS A KEY; ONE THAT SITS AT SEVERAL IS NOT.
    # by_text[key].pop(0) pairs a run with whichever identical line came first. A bill of
    # materials numbers its rows 1, 2, 3, so those keys point at different columns and the
    # pairing is arbitrary - measured on 332_bom_on_drawing, the same column 81 came back for
    # x = 77.9, 167.9 and 314.9, and the fitted ruler was 4x the width the .txt was written with.
    #
    # A page of identical dashes all at one column is a different thing: every pairing is the same
    # pairing, so dropping it would only shrink the fit for no reason. A duplicate is therefore
    # removed only when its occurrences disagree about the column - the case where the key carries
    # no information at all.
    by_text = {}
    for ln in lines:
        _k = ln.strip()
        if not _k:
            continue
        by_text.setdefault(_k, []).append(_column(ln))
    # A LINE THAT CARRIES SEVERAL CELLS STILL SAYS WHERE EACH CELL SITS.
    # A row is written as its cells, two or more spaces apart, so a source line that is the
    # second cell of a row no longer starts its own .txt line - and the whole-line map above
    # cannot see it at all. Reading each cell's own column from the row restores the pairs:
    # without this, joining rows cut t02's population on checkbox-acroform-08 from 32 pairs
    # to 12 and the two bad pairs it had always had crossed the 10 % bar. The column of a
    # cell is where its text starts in the line, which is the same quantity t02 asks about.
    for ln in lines:
        if "  " not in ln:
            continue
        _pos = 0
        for _seg in re.split(r"(?: {2,})", ln):
            if _seg.strip():
                _at = ln.index(_seg, _pos)
                by_text.setdefault(_seg.strip(), []).append(_at)
                _pos = _at + len(_seg)
    # A ONE-CHARACTER KEY HAS NO IDENTITY, SO IT IS NOT EVIDENCE ABOUT THE RULER.
    # "1", "+", "=", a Greek letter: the same character is set inside a sentence at one x and
    # stands alone as a display equation at another, so the pair it produces carries one
    # occurrence's x and another occurrence's column - and len(set(v)) == 1 does not catch it,
    # because the two occurrences are different characters in different places that happen to
    # spell the same one-character key. That pair then joins the fit with the pairs that mean
    # something. Measured 5 Dec over the whole corpus on one engine: dropping one-character keys
    # clears t02_position on eq-mixed-06 (the regression this run inherited) and on eq-display-02,
    # eq-inline-01, eq-integral-04, and moves no document the other way.
    by_text = {k: v for k, v in by_text.items() if len(set(v)) == 1 and len(k) > 1}
    pairs = []
    for x, _y, t in runs:
        key = t.strip()
        if by_text.get(key):
            pairs.append((x, by_text[key].pop(0)))
    pos = [(x, col) for x, col in pairs if col > 0]
    if not pos:
        return None, pairs
    ratios = sorted(x / col for x, col in pos)
    med = ratios[len(ratios) // 2]
    # THE MEDIAN IS NOT A FIT, AND IT CAN BE OUTVOTED BY A ROUNDING ARTEFACT.
    # Measured 26 Nov on 334_patent_document: 22 of 32 pairs are (x=28.0, col=5) - the body
    # margin, where round(28/5.1) = 5 inflates the ratio to 5.60 - and the other 10 are the
    # real ruler, 5.00-5.13. The median returns 5.600, the writer used 5.100, and the check
    # charged the document 69 % for its own estimator's error. At mid=5.100 all 32 pairs fit.
    # So the fit is the leverage-weighted least-squares slope through the origin,
    # mid = sum(x*col)/sum(col*col): a pair at column 60 is 144x the evidence of one at
    # column 5, which is the right weighting when the error is rounding of x/mid.
    # The fit is used only where it is a plausible character width AND does not contradict
    # the median outright; otherwise the median stands, so a degenerate pair set cannot
    # move the ruler into nonsense. Falsifiability unchanged: a .txt with randomised indents
    # destroys the linear relation, so the share falls and the document still fails - this is
    # an estimator fix, not a tolerance change.
    den = sum(col * col for x, col in pos)
    num = sum(x * col for x, col in pos)
    if den > 0:
        ls = num / den
        if POS_MID_MIN <= ls <= POS_MID_MAX and 0.5 * med <= ls <= 2.0 * med:
            return ls, pairs
    return med, pairs


def _src_cells(pages):
    """(x, y, text) for every DRAWN CELL - one entry per drawn text line.

    A table row is not a line on the page; it is a row of cells, each drawn at its own x
    with its own text. _src_runs() reports those cells as SPANS, which is the same object
    only while one cell is one span. _src_pages() reports them as LINES, which is the same
    object only while one cell is one line. Both are approximations of "cell"; the line is
    the better one, because a cell whose label is set in two faces is two spans and one
    line, and the .txt writes one piece for it.

    The y is a constant here because a cell's x is the only position t02 asks about, and
    the tuple shape is the one _ruler() already unpacks.
    """
    return [(l["x"], 0.0, l["text"]) for pg in pages for l in pg["lines"]
            if l["text"].strip() and not l.get("ann")]


def _furniture_key(text):
    """A furniture element's identity, with its counter folded out.

    A running head that reads "Page 3" on page 3 and "Page 4" on page 4 is ONE element
    that belongs on both pages, not two elements of one copy each. Digits are therefore
    normalised to "#": the check is that the element appears once per page it belongs to,
    and a page number that appears once is exactly right.
    """
    return re.sub(r"\d+", "#", " ".join(text.split()))


def _amount_at_end(line):
    """(start, end) of the amount a line ends with, or None."""
    m = AMOUNT_RE.search(line)
    return (m.start(), m.end()) if m else None


# The same amount, anywhere in a line: the row format puts a figure in the middle of its
# line, because the column to its right follows it on the same line.
# The same figure, anywhere in the line - but NOT when a character follows it that says the
# figure is not finished: "(117.00)" is a negative in parentheses and "117.00)" is not an
# amount that ends a column. Without the lookahead the parenthesised form matched as an
# extra occurrence of "117.00" and shifted the k-th-occurrence pairing, which then judged a
# correct column against the wrong row (salary-slip-factory-wages).
AMOUNT_ANY_RE = re.compile(AMOUNT_RE.pattern.replace("$", "") + r"(?![\d)])")


def _amounts_in(line):
    """[(token, end_column)] for every amount in the line, in the order drawn."""
    return [(m.group(0), m.end()) for m in AMOUNT_ANY_RE.finditer(line)]


# ---------------------------------------------------------------------------
# t02's pairing, and the coverage it is measured on
# ---------------------------------------------------------------------------

# The detail behind the last t02_position result: the coverage, the fitted ruler and why
# the check said what it said. The check's own tuple is (pairs, share, passed, applicable)
# and that shape does not change - every caller and test unpacks four values - so the
# coverage is reported BESIDE it, here and in the JSON, rather than inside it.
_LAST_T02 = {}


def _txt_pieces_by_page(lines):
    """[[(column, text)]] - the .txt read as PIECES, page by page.

    A piece is what a drawn cell becomes in the row format: a line carrying several cells
    (two or more spaces between them) splits into one piece per cell, each at its own
    column; a line that carries one cell is one piece at its leading column. Page breaks
    are TxtWriter's "\\f" line, which _txt_lines keeps on purpose.
    """
    pages = [[]]
    for ln in lines:
        if "\f" in ln and not ln.strip():
            pages.append([])
            continue
        if not ln.strip():
            continue
        col = _column(ln)
        text = ln.strip()
        pcs = []
        if "  " in ln:
            pos = 0
            for seg in re.split(r"(?: {2,})", ln):
                if seg.strip():
                    at = ln.index(seg, pos)
                    pcs.append(at)
                    pos = at + len(seg)
        if len(pcs) <= 1:
            pages[-1].append((col, text))
            continue
        padded = " " * col + text
        for k in range(len(pcs)):
            end = pcs[k + 1] if k + 1 < len(pcs) else len(padded)
            seg = padded[pcs[k]:end].strip()
            if seg:
                pages[-1].append((pcs[k], seg))
    return pages


def _unique_pairs(pages, tpages):
    """([(x, column)], drawn_cells) - one pair per text UNIQUE on its page on BOTH sides.

    THE PAIRING IS THE IDENTITY, NOT A QUEUE.
    The shipped pairing was

        by_text = {key: [columns]}      # kept when len(set(v)) == 1 and len(key) > 1
        for x, _y, t in runs:
            if by_text.get(key):
                pairs.append((x, by_text[key].pop(0)))

    `pop(0)` is a FIFO. Where a text occurs once on the page it is an identity and the pair
    is sound. Where it occurs k times - a column of "m", "s", "2", a table of "1"s, a
    repeated header - the pair carries one occurrence's x and another occurrence's column,
    and nothing in the code can tell. General per-piece pairing made eq-mixed-06 fall
    88 % -> 32 % on exactly those keys and substring matching made 87 -> 83; both tried to
    make the ambiguous pairs smarter. This drops them instead: a text that occurs twice on
    the page says nothing about which of the two is the .txt piece, so it is not evidence.

    The drawn object stays the CELL (_src_pages' lines, annotations excluded), because that
    is the object the .txt carries a piece for - a cell set in two faces is two spans and
    one cell, and pairing against spans would drop it for a reason that is not about
    position. Measured 5 Dec, same .txt, same process, 244 documents: this pairing against
    cells judges 228 documents with 0 failures; against spans it judges 225 with 0 failures
    (the reference implementation's own measurement) and abstains on three documents it can
    see enough of to judge once the cell is the unit - eq-inline-01 goes from 1 pair / 0.4 %
    coverage to 9 pairs / 39.1 %.
    """
    pairs = []
    n_cells = 0
    for pg, tpg in zip(pages, tpages):
        cells = [l for l in pg["lines"] if l["text"].strip() and not l.get("ann")]
        n_cells += len(cells)
        sx = {}
        for l in cells:
            sx.setdefault(l["text"], []).append(l["x"])
        tc = {}
        for col, text in tpg:
            tc.setdefault(text, []).append(col)
        for text, xs in sx.items():
            # A ONE-CHARACTER KEY HAS NO IDENTITY even when it occurs once per page side:
            # "1" inside a sentence and "1" standing alone as a numbered row are the same
            # character in two places, and the .txt's single "1" is then paired with
            # whichever one this page drew. Same reason _ruler() drops them.
            if len(xs) != 1 or len(text) < 2:
                continue
            cols = tc.get(text) or []
            if len(cols) == 1:
                pairs.append((xs[0], cols[0]))
    return pairs, n_cells


def _t02_position(pages, lines):
    """(pairs, share, passed, applicable) - the horizontal-position check.

    For every text that occurs exactly once among a page's drawn cells and exactly once
    among the page's .txt pieces, the piece must sit at the column the cell's x says:

        col == round(x / charW)      within max(2, 8 % of col)

    where charW is the leverage-weighted least-squares slope through the origin fitted
    from those same pairs. The share of pairs that hold is the score, the bar is 90 %, and
    a document below COVERAGE_MIN abstains rather than passing on a sliver of the page.

    THE TOLERANCE IS PROPORTIONAL TO THE COLUMN, BECAUSE THE ERROR IS.
    A PROPORTIONAL font has no single character width, so `mid` is an estimate and the
    writer's own width is a different estimate. If they disagree by a relative amount e,
    then col_actual = col_expected * (1 + e) - the error grows with the column, which is
    why a flat tolerance of 2 characters passed lines near the left margin and failed the
    same document's right-aligned running heads by 3 and 4. Measured 19 Nov on the 15
    failing documents: 58_header_rule_footer_rule has passing lines at x=56 and failing
    ones at x=423 and x=503, off by exactly 3. 8 % is the point where a document whose
    lines all sit on one ruler still passes and a document whose columns genuinely
    disagree does not; it is a bound on how far two estimates of a quantity that does not
    exist may differ, not a fitted number.

    AND A RULER THAT DOES NOT FIT AT ALL IS NOT A FAILING DOCUMENT. 041122 and
    332_bom_on_drawing come back with mid = 1.002 and 3.907: the fit itself collapsed, so
    the check is not measuring position, it is measuring its own failure to calibrate.
    Those abstain. A character width is a physical quantity - body text is 2 to 20 pt per
    character - and inside that range a ruler that does not explain the lines means the
    lines are in the wrong place, which is a failure. Abstaining only when the fit is
    implausible is deliberate: an earlier version abstained whenever the worst residual
    exceeded 25 %, and that swallowed a real failure (310_court_judgment with shuffled
    indents came back "cannot judge" instead of "wrong").
    """
    tpages = _txt_pieces_by_page(lines)
    pairs, n_cells = _unique_pairs(pages, tpages)
    pos = [(x, col) for x, col in pairs if col > 0]
    cov = round(100.0 * len(pairs) / n_cells, 1) if n_cells else 0.0
    out = {"pairs": len(pairs), "share": 100, "mid": None, "coverage_pct": cov,
           "coverage_min": COVERAGE_MIN, "verdict": "abstain", "reason": ""}
    _LAST_T02.clear()
    _LAST_T02.update(out)

    def done(tup, verdict, reason=""):
        out["verdict"], out["reason"] = verdict, reason
        _LAST_T02.update(out)
        return tup

    if not pairs:
        return done((0, 100, True, False), "abstain",
                    "no text is unique on its page on both sides - nothing to judge")
    if not pos:
        # ENOUGH PAIRS TO JUDGE AND NOT ONE OF THEM AT A POSITIVE COLUMN: every line of the
        # .txt is flat against the margin. That is not a document too short to judge, it is
        # a document whose indentation is gone, and turning it into an abstain would make
        # the one fault t02 exists for a silent pass. IT IS CHECKED BEFORE THE COVERAGE
        # FLOOR for the same reason: flattening does not change which texts are unique, so
        # a flattened .txt has exactly the coverage it had before - and it must still FAIL
        # on the ones the floor would otherwise have excused.
        return done((len(pairs), 0, False, True), "fail",
                    "every judged line is flat against the margin")

    den = sum(col * col for _x, col in pos)
    num = sum(x * col for x, col in pos)
    mid = (num / den) if den > 0 else None
    out["mid"] = None if mid is None else round(mid, 3)
    if not mid or not (POS_MID_MIN <= mid <= POS_MID_MAX):
        return done((len(pairs), 0, True, False), "abstain",
                    "the ruler collapsed (mid %s outside 2-20 pt)"
                    % (None if mid is None else round(mid, 2)))

    good = sum(1 for x, col in pairs
               if abs(col - round(x / mid))
               <= max(POS_TOLERANCE, POS_DRIFT * round(x / mid)))
    share = round(100.0 * good / len(pairs))
    out["share"] = share
    _LAST_T02.update(out)
    if len(pairs) < 3:
        return done((len(pairs), share, True, False), "abstain",
                    "fewer than 3 pairs - too little to judge")
    if share < 90:
        # A FAIL IS A FAIL WHATEVER THE COVERAGE. Withholding this would hide a defect the
        # check has already seen on the lines it did read.
        return done((len(pairs), share, False, True), "fail",
                    "%d of %d identity-grade pairs sit off their drawn x"
                    % (len(pairs) - good, len(pairs)))
    if cov < COVERAGE_MIN:
        # THE FALSE PASS THIS FLOOR EXISTS FOR. The pairs agree, but they are a corner of
        # the page, and a PASS would claim the whole of it.
        return done((len(pairs), share, True, False), "abstain",
                    "measured %.1f %% of the page's drawn cells, below the %.0f %% floor "
                    "- a pass here would speak for too little of the document"
                    % (cov, COVERAGE_MIN))
    return done((len(pairs), share, True, True), "pass")


def _ocr_sidecar_text(src_pdf):
    """The words OCR read for a page that has no text layer, or None.

    A SCANNED PAGE HAS NO GLYPH TRUTH, AND "NO SOURCE" IS NOT "NO TEXT". glyph_truth() walks
    the page's content streams; a scan has none, so it returns "" and every check that reads
    the source side abstains - which the tracker then reports as [txt-unmeasured], and which
    said nothing at all about the .txt those pages DO have.

    The engine does not read a scan either: ConvertAll reads `<name>.ocr.json` beside the PDF
    (see pod-prep.sh / ocr-sidecar.py) and writes that text. So for these pages the honest
    source side is the sidecar the writer was handed, and comparing against it measures THE
    WRITER - did it carry the text it was given, in the words and the count it was given -
    and says nothing about OCR quality, which is a different leg with its own open items
    (FINDINGS/OCR-FINAL-STATE-TWO-ITEMS-OPEN-05DEC-agent.md).

    WHAT STILL ABSTAINS. Every check that needs a POSITION - t02_position, t08_line_order,
    t09_page_furniture, t13_amount_columns - because the sidecar is text and no columns, and
    a check must never be judged on a ruler it could not fit. t03_symbols stays judged: the
    sidecar's symbols are the page's symbols as far as anything here can tell.
    """
    side = os.path.splitext(src_pdf)[0] + ".ocr.json"
    if not os.path.isfile(side):
        return None
    try:
        import json as _json
        with open(side, encoding="utf-8") as fh:
            doc = _json.load(fh)
    except Exception:
        return None
    pg = doc.get("pages")
    if not isinstance(pg, list):
        return None
    pg = [x if isinstance(x, str) else "" for x in pg]
    txt = "\n\n".join(pg)
    return (txt, pg) if txt.strip() else None


# The checks that need a ruler the source drew. On an OCR source there is no ruler.
POSITION_CHECKS = ("t02_position", "t08_line_order", "t09_page_furniture",
                   "t13_amount_columns")


def compare(src_pdf, txt_path):
    """Every check, as {id: (source_value, txt_value, passed, applicable)}."""
    truth_text, truth_stats = glyph_truth(src_pdf)
    _LAST_TRUTH.clear()
    _LAST_TRUTH.update(truth_stats)
    src_text = truth_text
    src_from_ocr = False
    ocr_pages = None
    if not (truth_text or "").strip():
        _ocr = _ocr_sidecar_text(src_pdf)
        if _ocr:
            src_text, _ocr_pg = _ocr
            src_from_ocr = True
            truth_stats = dict(truth_stats)
            truth_stats["source"] = "ocr"
            # The sidecar's own page list, in the shape the page-level checks read. A page
            # here is the block of lines OCR read for one page of the scan; a line has text
            # and no x, which is why every position check abstains on an OCR source.
            # THE UNIT IS THE BLOCK, NOT THE LINE, BECAUSE THE WRITER'S IS.
            # ConvertAll splits the sidecar on blank lines and writes ONE paragraph per block
            # (PdfToWord: ocrText.split("\\n\\s*\\n")), joining the block's lines with a space.
            # Counting physical lines here would charge every scan with a collapse it did not
            # commit: measured on hand-note-plain-02, 15 physical lines against 9 .txt lines,
            # which are exactly its 9 blocks.
            ocr_pages = [{"lines": [{"text": re.sub(r"\s*\n\s*", " ", b).strip(), "x": 0.0,
                                    "by": float(i)}
                                    for i, b in enumerate(re.split(r"\n\s*\n", pg)) if b.strip()]}
                         for pg in _ocr_pg]
    runs = _src_runs(src_pdf)
    lines = _txt_lines(txt_path)
    txt_text = "\n".join(lines)
    c = {}

    # ---- t01 word accuracy -------------------------------------------------
    # Lost words only. Extra words are a different fault, and counting them here would
    # make one duplicated line look like a document that dropped text. t12 owns them.
    from collections import Counter
    sw, tw = _words(src_text), _words(txt_text)
    if sw:
        lost = sum((Counter(sw) - Counter(tw)).values())
        # A WORD BOUNDARY IS WHERE THE TWO SIDES ARE ALLOWED TO DISAGREE - A CHARACTER IS NOT.
        #
        # This check charges LOST TEXT. When the .txt carries every non-space character the
        # page drew (the character deficit below is zero) then no text can have been lost: a
        # source token the counter calls "missing" is a REGROUPING of characters that are all
        # there, and the two sides are disagreeing about where a word ends, not about what the
        # document says. t12_word_invention already owns the surplus direction of the same
        # multiset, and _strip_punct's own note states the principle: "a word boundary is
        # where the two sides are allowed to disagree".
        #
        # Measured 27 Nov on the three documents this check fails. 39_small_caps_letter_spacing
        # draws 'M Y S U R U 57 0 0 05' where the .txt has 'M Y S U R U 570 005' - the
        # extractor breaks at 0.15 em of letter spacing, the writer at 0.18, and this document
        # sits between the two - and 77_arabic_rtl_document draws the digit FUSED to the Arabic
        # word in visual order (':التاريخ5') where the .txt separates them. Both were charged
        # 8 lost tokens; both have zero character deficit.
        #
        # FALSIFIABILITY IS UNCHANGED, AND THE CAP IS NOT A TOLERANCE. A .txt that drops a word
        # drops its characters, so the deficit is non-zero and the word is still charged - the
        # case test_txt_checks.py's "a word is missing" fixture exercises. A .txt that carries
        # the characters but scrambles their order is t08's finding, and a .txt that carries
        # them twice is t12's. This can only LOWER a lost count, so no document can regress.
        #
        # TWO CHARACTERS ARE NOT COUNTED IN THIS DEFICIT.
        #
        # 1. A CONTROL CHARACTER. _words() turns every one into a separator (_CTL), so it can
        #    never be part of a word on either side: it is not text a reader lost. Counting it
        #    let a single U+0015 in the source stop the cap and charge every boundary
        #    disagreement as a lost word - measured 5 Dec on eq-display-02, whose whole
        #    10-token loss is one U+0015 (93.9 against the 99 bar), and eq-matrix-05, whose ten
        #    are five U+0014 and five U+0015 (94.6). Both are 100.0 with it left out.
        #
        # 2. A CHARACTER THE PAGE DRAWS TWICE AT ONE POINT. A reader sees one, and the writer
        #    emits one - see the dup_chars census in glyph_truth(). Counted twice here, it
        #    stopped the cap on three documents that lost nothing (devanagari, gujarati,
        #    telugu).
        src_c = Counter(ch for ch in _CTL.sub("", src_text) if not ch.isspace())
        src_c -= Counter(truth_stats.get("dup_chars") or {})
        txt_c = Counter(ch for ch in _CTL.sub("", txt_text) if not ch.isspace())
        if not (src_c - txt_c):
            lost = 0
        acc = round(100.0 * (len(sw) - lost) / len(sw), 1)
        c["t01_word_accuracy"] = (100, acc, acc >= MIN_ACCURACY, True)
    else:
        c["t01_word_accuracy"] = (0, 100, True, False)

    # ---- t02 position ------------------------------------------------------
    # Self-calibrating: the character width is derived from the pairs themselves, so the
    # check does not depend on the engine's choice of ruler, only on whether one ruler
    # explains every line. Columns that drift will not fit one.
    #
    # THE PAIRING IS AN IDENTITY, AND THE SCORE IS REPORTED WITH THE COVERAGE IT WAS
    # TAKEN ON. The shipped pairing matched a drawn cell to a .txt line through
    # by_text[key].pop(0), which is a FIFO: where a text occurs k times on the page - a
    # column of "m", a table of "1"s, a repeated header - the pair carries one occurrence's
    # x and another occurrence's column and nothing can tell. _unique_pairs keeps only
    # texts that occur EXACTLY ONCE on the page on both sides, so every pair it produces is
    # the same object on the two sides. That is a smaller population, and on some documents
    # it is a small enough corner of the page that a PASS would be a false pass - so a
    # document below COVERAGE_MIN abstains instead of passing. See _t02_position and
    # COVERAGE_MIN for the measurement behind both.
    #
    # The drawn object is still the CELL (_src_pages' lines), not the span: b8447c4a writes
    # a table row on ONE .txt line, so the object the .txt carries a piece for is the cell.
    # Measured 5 Dec over the corpus, 244 documents, same .txt, same process: pairing cells
    # judges 228 documents, pairing spans judges 225, and the three the cell pairing can
    # judge are documents the span pairing abstains on for a reason that is not position
    # (a cell set in two faces is two spans with two different texts, so neither is unique).
    pages = _src_pages(src_pdf)
    # t08_line_order and t13_amount_columns both need a column ruler, and they have always
    # taken it from this fit. It is kept exactly as it was - fitted on the shipped pairing
    # over the drawn cells - so that replacing t02's pairing moves t02 and nothing else.
    # t02 fits its OWN ruler, on the identity-grade pairs alone: that is the ruler its score
    # is a share of, and it is reported as _LAST_T02["mid"].
    mid, _ruler_pairs = _ruler(_src_cells(pages), lines)
    c["t02_position"] = _t02_position(pages, lines)

    # ---- t03 symbols -------------------------------------------------------
    # Only characters above ASCII, and now only the ones the page DRAWS: the set comes
    # from glyph truth, so a symbol the declaration hid is a symbol this check can see.
    # A symbol the source had and the .txt lost is a real loss; a symbol the .txt gained
    # is not this check's business - t07 counts both directions.
    s_sym = {ch for ch in src_text if ord(ch) > 127}
    t_sym = {ch for ch in txt_text if ord(ch) > 127}
    missing = s_sym - t_sym
    c["t03_symbols"] = (len(s_sym), len(s_sym) - len(missing), not missing,
                        len(s_sym) > 0)

    # ---- t04 structure -----------------------------------------------------
    # DEMOTED. It stays because it is the only check that asks a ratio question, and a
    # ratio catches the one collapse nothing else does - twenty rows glued onto one line
    # with every word and every column intact. But it changes verdict on 0 of 844
    # mutants, so it is not the primary structure check and t08_line_order is. It is
    # reported as a check and not as the verdict.
    # An empty .txt is t10's finding, not this one: a file with no lines has no structure
    # to compare, and restating the emptiness here would put two ids on one fault.
    src_lines = _src_row_count(ocr_pages if src_from_ocr else pages)
    src_segs = (len([ln for pg in ocr_pages for ln in pg["lines"]])
                if src_from_ocr else _src_line_count(src_pdf))
    # TWO BOUNDS, EACH FROM A QUANTITY THE PAGE ACTUALLY HAS.
    #
    # The .txt must not carry FEWER lines than the page's rows (that is a collapse: rows
    # glued together), and must not carry MORE than its drawn segments (that is an
    # explosion: one line broken into several). Both bounds are measured from the page, and
    # the slack on each is the same MAX_LINE_DRIFT the check always used.
    #
    # The band used to be symmetric about the SEGMENT count, because the format wrote one
    # line per segment. The format now writes one line per ROW, and a row can hold 20
    # segments, so a segment-anchored band charged a faithful row-per-line file 8x too few
    # lines: measured on the 244-document corpus, 126 documents failed t04 after the writer
    # joined rows and 0 of them had lost a row. Anchoring the floor on rows and the ceiling
    # on segments says the same thing the check always said - nothing collapsed, nothing
    # exploded - without asserting which of the two the writer chose.
    if src_lines and src_segs and lines:
        ok = (len(lines) >= src_lines / MAX_LINE_DRIFT
              and len(lines) <= src_segs * MAX_LINE_DRIFT)
        c["t04_structure"] = (src_lines, len(lines), ok, True)
    else:
        c["t04_structure"] = (src_lines, len(lines), True, False)

    # ---- t06 encoding ------------------------------------------------------
    # The writer declares UTF-8 and this reader reads UTF-8, so the two agree and the
    # file must decode. Three ways a .txt arrives unreadable while the other checks stay
    # green:
    #   * a byte of a multi-byte sequence is lost or flipped. The real production case
    #     is the tail of a truncated write - FileOutputStream is not atomic, and a
    #     process killed mid-write leaves a file that ends inside a character;
    #   * the engine is switched to the platform default charset, which on a non-UTF-8
    #     host writes cp1252 and still looks like text to every editor;
    #   * a BOM, legal UTF-8, which puts an invisible character at the head of the
    #     first line of every .txt.
    # U+FFFD is counted as well as the strict decode: a file that already carries one
    # has the same defect one layer up, where something put "cannot represent this"
    # into the string and the writer then wrote it faithfully.
    #
    # REBUILT: the source side used to be the constant 0, which made the check a claim
    # about the .txt alone wearing a comparison's clothes - it could not say what it had
    # read, so a run that never opened the PDF scored the same as one that did. The
    # source side is now the number of glyphs glyph truth walked, which is non-zero on
    # every document that has any text at all, and the defect count is unchanged. The
    # pair now reads "N characters were read from the glyphs; 0 of them arrived
    # undecodable".
    raw, enc_err = _txt_bytes(txt_path)
    fffd = txt_text.count("\ufffd")
    bom = raw.startswith(b"\xef\xbb\xbf")
    c["t06_encoding"] = (truth_stats["glyphs"],
                         fffd + (1 if bom else 0) + (1 if enc_err else 0),
                         not enc_err and fffd == 0 and not bom,
                         truth_stats["glyphs"] > 0)

    # ---- t07 symbol counts -------------------------------------------------
    # t03 asks whether a symbol survived AT ALL. This asks whether it survived as many
    # times as the page drew it, which is the question a reader of the .txt has: a price
    # list whose rupee sign appears once where the page printed it five times has lost
    # four of them, and a set cannot say so.
    #
    # Two directions, and they are different faults:
    #   lost      a source symbol carried fewer times than the page drew it;
    #   invented  a character in the .txt the page never drew - U+FFFD from a bad
    #             decode, mojibake from a charset mistake, a glyph from a fallback font.
    # The invented direction runs on every document, including the ones whose source
    # carries no non-ASCII at all and on which t03 is vacuous: a .txt cannot invent a
    # character and be right. The reported pair is the total on each side, so the row
    # carries the size of the question - source=6 txt=5 is a loss of one, source=0 txt=0
    # is a document with nothing to lose, and the applicability flag says which.
    s_cnt = {}
    for ch in src_text:
        if ord(ch) > 127:
            s_cnt[ch] = s_cnt.get(ch, 0) + 1
    # A CHARACTER THE PAGE DRAWS TWICE AT ONE POINT IS ONE CHARACTER.
    #
    # glyph_truth() already censuses this (stats["dup_chars"]) and t01_word_accuracy already
    # subtracts it - see its note "A CHARACTER THE PAGE DRAWS TWICE AT ONE POINT. A reader sees
    # one, and the writer emits one". t07 did not, so it charged the .txt for a glyph the page
    # double-drew at the same origin and the writer rightly emitted once, and that made the
    # .txt look like it had LOST a symbol it had carried faithfully.
    #
    # Measured 06 Dec over the corpus: the duplicate census is exactly the whole t07 loss on
    # four Indic documents - devanagari-heavy-08 (y 26, anusvara 12), kannada-05 (aa 37, i 1),
    # gujarati-04 (sa 9), telugu-03 (aa 5, uu 5) - and empty on every document that passes, so
    # subtracting it can only turn a FAIL into a PASS and cannot invent a loss. Same instrument,
    # same census, as t01.
    for _ch, _n in (truth_stats.get("dup_chars") or {}).items():
        if _ch in s_cnt:
            # FLOORED AT ONE, NOT DELETED. The census can now subtract more than one copy of a
            # character (the ActualText rule counts every duplicate text mode added), and
            # `del s_cnt[_ch]` on a character the .txt legitimately carries made t07 report it
            # as INVENTED - a pass turned into a failure by the instrument. Keeping one copy
            # means a character the page draws can never leave the census, so `invented` can
            # only ever name a character the page does not draw, which is what it is for.
            s_cnt[_ch] = max(1, s_cnt[_ch] - _n)
    t_cnt = {}
    for ch in txt_text:
        if ord(ch) > 127:
            t_cnt[ch] = t_cnt.get(ch, 0) + 1
    short = {ch: (n, t_cnt.get(ch, 0)) for ch, n in s_cnt.items()
             if t_cnt.get(ch, 0) < n}
    invented = sorted(ch for ch in t_cnt if ch not in s_cnt)
    c["t07_symbol_counts"] = (sum(s_cnt.values()), sum(t_cnt.values()),
                              not short and not invented,
                              bool(s_cnt) or bool(t_cnt))

    # ---- t08 line order ----------------------------------------------------
    # t02 asks whether a line sits at the right column. It does NOT ask whether the lines
    # arrive in the order the page drew them, because it indexes the .txt by text and
    # pops the first column it finds - a .txt that reads the page backwards satisfies
    # every (text, column) pair it contains.
    #
    # The predicate is the pair, not the text. A document with a repeated header, or a
    # table whose cells repeat ("Yes", "Yes", "Yes"), has the same text many times over,
    # so text alone cannot say which copy is out of place; text together with the column
    # it sits at can, and it is the same pair t02 already calibrated a ruler for.
    #
    # A pair the .txt does not contain at all is not this check's finding - a lost line
    # is t01's, and counting it here would put two ids on one fault. Only pairs that ARE
    # present are ordered, which is why source counts partners rather than source lines.
    src_seq = []
    for pg in pages:
        # MEASURED 21 Nov: this check was reading PyMuPDF's CONTENT-STREAM order - the order
        # the page painted its glyph runs - and calling it line order. A page that paints a
        # chart axis bottom-up, or a table from its last row, therefore scored as broken even
        # when the .txt was in correct reading order. Falsified both ways: a synthetic page
        # painted D,C,B,A with the .txt in A,B,C,D order FAILED before this line and PASSES
        # after it; the same page with the .txt deliberately swapped still FAILS (so the check
        # is not merely quiet), and a .txt in paint order that passed before now fails.
        # The ground truth is the reader's order: page by page, top to bottom.
        for ln in sorted((l for l in pg["lines"] if l.get("upright", True)),
                         key=lambda l: (round(l.get("by", l["y"]), 1), l["x"])):
            src_seq.append(ln)
    txt_seq = [(ln.strip(), _column(ln)) for ln in lines]
    # The COLUMN is what decides which pairs are comparable, not just what identifies a
    # line. A form that puts "Invoice Date" at column 11 and "Order Ref" at column 60 is
    # two columns, and a writer may read the right one before returning to the left - a
    # legitimate reading of the page, and the one the engine actually produces. Two lines
    # in the SAME column cannot swap: their vertical order IS the reading order. So the
    # predicate is (text, column) to identify a line and column to scope the comparison.
    #
    # MEASURED: this is what separates a real inversion from the 131 documents a strict
    # whole-page sequence called broken. See the consolidation note in the report.
    txt_seq = [(ln.strip(), _column(ln)) for ln in lines]
    txt_cols = {}
    for idx, (t, col) in enumerate(txt_seq):
        txt_cols.setdefault(t, set()).add(col)
    # A source line is a PARTNER when the .txt carries its text at a column the page's
    # own x agrees with. A line that is not a partner is not this check's finding - a
    # lost line is t01's, and counting it here would put two ids on one fault.
    # ORDER IS ONLY JUDGED WHERE A LINE'S IDENTITY IS UNIQUE.
    #
    # A document repeats lines - a table of "Yes", a running head, a 60-page report whose
    # every page carries the same footer - and the .txt has no page marker to say which
    # copy a line belongs to (t11 is the check that would give it one, and the engine does
    # not write it yet). With two copies on each side, "which copy moved" has no answer,
    # and a check that picks one anyway reports an inversion whenever a copy is merely
    # missing - which is t01's fault, not this one's. So a text that occurs more than once
    # on either side is not ordered by this check; it is counted in the abstention and
    # left to the checks that can see it.
    from collections import Counter as _C
    src_occ = _C(ln["text"] for ln in src_seq)
    txt_occ = _C(t for t, _c in txt_seq)
    # Compare order WITHIN a column, and only for lines whose identity is unique.
    #
    # Within a column, because two columns can legitimately be read in either order - a
    # form's right-hand column before returning to the left is what the engine does and
    # it is a fair reading of the page. Across the whole document, a writer that reads
    # column two first looks like 102 broken documents; measured, that is exactly what a
    # whole-page subsequence reported.
    #
    # Unique identity, because with two copies of a line on each side "which copy moved"
    # has no answer without a page marker in the .txt, and a check that picks one anyway
    # reports an inversion whenever a copy is merely missing - which is t01's fault.
    src_by_col = {}
    txt_by_col = {}
    for idx, (t, col) in enumerate(txt_seq):
        txt_by_col.setdefault(col, []).append(t)
    for ln in src_seq:
        if not mid:
            break
        if src_occ[ln["text"]] != 1 or txt_occ.get(ln["text"], 0) != 1:
            continue
        want = round(ln["x"] / mid)
        bucket = None
        for cand in range(want - POS_TOLERANCE, want + POS_TOLERANCE + 1):
            if cand in txt_by_col and ln["text"] in txt_by_col[cand]:
                bucket = cand
                break
        if bucket is None:
            continue
        src_by_col.setdefault(bucket, []).append(ln["text"])
    import difflib
    partners = 0
    in_order = 0
    for bucket, srcs in src_by_col.items():
        partners += len(srcs)
        # The longest common subsequence, not a cursor walked down the .txt. A cursor
        # advances past a line that is missing and every line after it reads as out of
        # order; a subsequence charges one line for one line.
        sm = difflib.SequenceMatcher(None, srcs, txt_by_col.get(bucket, []),
                                     autojunk=False)
        in_order += sum(b.size for b in sm.get_matching_blocks())
    if partners >= 3:
        c["t08_line_order"] = (partners, in_order, in_order == partners, True)
    else:
        c["t08_line_order"] = (partners, in_order, True, False)

    # ---- t09 page furniture ------------------------------------------------
    # A running head, a footer, a page number: an element that belongs to a page and
    # appears on it. The .txt owes one copy per page it belongs to - not one copy for the
    # document, which is what a writer that de-duplicates repeats produces, and not two,
    # which is what a writer that emits a header once per paragraph produces.
    #
    # Furniture is identified by POSITION as well as repetition: it lives in the top or
    # bottom band of the page. A heading that repeats on four pages is a heading, and
    # this check must not count it.
    #
    # THE BAND IS PART OF THE ELEMENT'S IDENTITY, AND POOLING THE TWO BANDS WAS A FALSE
    # POSITIVE. The sentence above says furniture lives in the top OR the bottom band, and
    # the code then threw the band away and counted a text seen on two pages at the TOP and
    # on one page at the BOTTOM as "on three pages". Measured 22 Dec on
    # 041122-Account_Opening_Form: its date-entry field ("Date D D M M Y Y Y Y") is drawn
    # top-right on pages 1 and 3 and bottom-left on page 2, so 'Date', 'D', 'M' and 'Y'
    # each pooled to 3 pages and became "running heads" - owed 29, present 68. None of the
    # four is furniture: the page draws them once per field, the .txt carries them once per
    # field, and the file is faithful. A form field label that moves between bands is not a
    # running head, which is what the band test exists to say.
    #
    # Measured over all 244 documents with the two rules side by side: the verdict moves on
    # exactly 2 documents, both of them this form pair, both from FAIL to not-applicable.
    # No document goes from pass to fail. Every one of the 65 elements the corpus actually
    # carries sits in one band on every page it appears on, with an x spread of 0.0 pt, so
    # the band-split leaves them untouched.
    element_pages = {}
    for pg in pages:
        h = pg["height"] or 1.0
        for ln in pg["lines"]:
            _top = ln["y"] <= h * FURNITURE_BAND
            _bot = ln["y"] >= h * (1.0 - FURNITURE_BAND)
            if not (_top or _bot):
                continue
            _k = (_furniture_key(ln["text"]), "T" if _top else "B")
            element_pages.setdefault(_k, {})
            element_pages[_k][pg["number"]] = element_pages[_k].get(pg["number"], 0) + 1
    # A key with no letter in it is not furniture. _furniture_key folds every digit to
    # "#", so a page of numeric table cells folds to a handful of keys that repeat on
    # every page and pass FURNITURE_MIN_PAGES - on 324_loan_amortisation_schedule three
    # such keys ('#', '#,#,#.#', '#,#.#') invented 18 owed and 1437 present out of table
    # data. A running head or footer carries at least one letter; a column of amounts
    # does not. Removing an element removes its owed and its present by the same amount,
    # so this can never turn a pass into a fail.
    elements = {k: v for k, v in element_pages.items()
                if len(v) >= FURNITURE_MIN_PAGES and any(ch.isalpha() for ch in k[0])}
    # The distinct TEXTS, in a stable order, because the .txt is matched on text alone.
    _element_texts = sorted({k[0] for k in elements})
    # THE ELEMENT IS FOUND INSIDE A LINE, NOT ONLY AS A WHOLE LINE.
    # A running foot and its page number are drawn on ONE baseline, so the row format
    # writes them on one line: "United Coffee Estates Company Limited  ·  Notice of AGM
    # 2025     Page 1". Matching the element against the whole stripped line missed it and
    # charged 9 documents for furniture they carry - bank-statement-5-pages, 324_loan_
    # amortisation_schedule, gst-invoice-multipage-item-table and 6 others. The element's
    # identity is still its folded text; what changed is that the text may sit inside a
    # longer line, which is what the page drew.
    txt_furniture = Counter()
    for ln in lines:
        _f = " " + _furniture_key(ln) + " "
        # ON WORD BOUNDARIES, OR A TWO-LETTER HEAD MATCHES EVERY LINE THAT BEGINS WITH ITS
        # LETTERS. Measured on gst-invoice-multipage-item-table: the element "BH" (a logo's
        # initials, drawn in the top band of all 4 pages) matched 11 lines because
        # "BHL/2025-26/041" contains it, and the check reported 50 present against 43 owed
        # for furniture the file carries exactly once each.
        #
        # AND ONLY THE LONGEST MATCH, WHERE ONE ELEMENT SITS INSIDE ANOTHER. A page whose
        # foot reads "Page 1 of 3 · 24 records · single column layout" also draws the
        # element "Page 1 of 3", so the short key matched that line too and every such page
        # counted twice: measured on very-long-single-column-table, 3 owed against 6 present
        # for a foot the file carries once per page. Two elements drawn SIDE BY SIDE on one
        # row still both count, because neither span contains the other.
        _spans = []
        for _k in _element_texts:
            if not _k:
                continue
            _at = _f.find(" " + _k + " ")
            if _at >= 0:
                _spans.append((_at, _at + len(_k) + 2, _k))
        for _a, _b, _k in _spans:
            if any(_a2 <= _a and _b <= _b2 and (_a2, _b2) != (_a, _b)
                   for _a2, _b2, _k2 in _spans):
                continue
            txt_furniture[_k] += 1
    owed = 0
    present = 0
    # THE TEXT IS WHAT THE .txt IS MATCHED ON, AND THE BAND IS NOT. A key drawn in both
    # bands owes both copies (below) but there is only one text in the file, so present is
    # summed once per distinct text. Summing it once per (text, band) group counted the same
    # lines twice and turned gst-invoice-multipage-item-table from 43/43 PASS into 43/51
    # FAIL - a regression invented by the measurement, which is why this loop is written
    # against _element_texts and not against `elements`.
    for _text in _element_texts:
        present += txt_furniture.get(_text, 0)
    for key, pgs in elements.items():
        # owed is counted PER DRAWN OCCURRENCE, not per page. A document that prints
        # "Page N of 4" twice on each page (top band and bottom band) owes 8 copies and
        # the writer that emits all 8 is correct; counting one per page charged
        # gst-invoice-multipage-item-table 39 owed against 43 present for a 4-copy surplus
        # it had actually drawn. A writer that drops a second copy now shows as a deficit,
        # which is the fault this check is for.
        owed += sum(pgs.values())
        # NOT min(txt_furniture, len(pgs)). The cap made present <= owed always, so
        # present == owed held whenever there were AT LEAST enough copies and the check
        # could only ever see missing furniture, never duplicated furniture - while its
        # stated meaning is "one copy of each running head per page it belongs to".
        # A falsifiability test duplicated every head three times and it still passed.
    c["t09_page_furniture"] = (owed, present, present == owed, owed > 0)

    # ---- t10 page completeness ---------------------------------------------
    # Every page of the source contributes at least one line to the .txt. This is the
    # only check that can see a whole page go missing from the middle of a long document:
    # the words that are left are all correct, the columns are all correct, and the line
    # count of a 60-page file that lost page 30 is 98 % of what it should be - inside
    # t04's drift and inside t01's 98 %. Dropping one page of sixty is a 1.7 % loss, so
    # the accuracy floor is below it by construction.
    #
    # A page that drew nothing owes nothing: an image-only page is not a page the writer
    # failed to write, and counting it would fail every scanned document in the corpus.
    # Contribution is measured in WORDS, not in whole lines. A writer that glues a page's
    # rows onto one line still contributed every word of that page, and a page-level
    # check that demands an exact line has no business calling that page missing - the
    # line structure is t04's question. Half the page's words is the bar: a dropped page
    # contributes none, a re-wrapped or re-ordered page contributes all of them.
    txt_word_count = Counter(_strip_punct(w) for w in _words(txt_text))
    # A page is identified by the words only IT carries. "of", "the" and "text" appear on
    # every page, so a share-of-words test calls a dropped page present whenever its
    # common words survive elsewhere - measured on a 60-page file whose pages share their
    # vocabulary, that test saw nothing at all. The words unique to one page are the ones
    # whose absence means that page is gone. A page that carries no unique word is judged
    # on its words as a whole, and that limitation is written down rather than hidden.
    page_words = []
    for pg in (ocr_pages if src_from_ocr else pages):
        page_words.append(set(_strip_punct(w) for w in
                              _words(" ".join(ln["text"] for ln in pg["lines"]))))
    df = Counter()
    for ws in page_words:
        for w in ws:
            df[w] += 1
    owed_pages = 0
    contributed = 0
    for pg, ws in zip(pages, page_words):
        if not pg["lines"]:
            continue
        owed_pages += 1
        if not ws:
            contributed += 1
            continue
        unique = [w for w in ws if df[w] == 1]
        if unique:
            # ONE of the page's own words is enough. The question is whether the page is
            # represented in the .txt at all; how much of it survived is t01's question,
            # and a bar of "most of them" here would fail a page for a word loss and put
            # two ids on one fault. A dropped page has none of its own words, because
            # they exist nowhere else.
            if any(txt_word_count.get(w, 0) for w in unique):
                contributed += 1
        else:
            pw = Counter(_strip_punct(w) for w in
                         _words(" ".join(ln["text"] for ln in pg["lines"])))
            present = sum(min(n, txt_word_count.get(w, 0)) for w, n in pw.items())
            if present * 2 >= sum(pw.values()):
                contributed += 1
    c["t10_page_completeness"] = (owed_pages, contributed,
                                  contributed == owed_pages, owed_pages > 0)

    # ---- t11 page breaks ---------------------------------------------------
    # A document of N pages carries N-1 U+000C separators. A .txt with no separator is
    # not a text file with a cosmetic gap: nothing in it says where a page ended, so a
    # reader cannot tell a two-column page from two pages, and every per-page question
    # has to be answered by re-reading the PDF.
    #
    # MEASURED TODAY: 0 of the 211 documents carry a separator, and 334 boundaries exist
    # to mark. The engine does not emit the mark and TxtWriter.java:86 strips it -
    # replaceAll("[\\u0000-\\u0008\\u000B\\u000C\\u000E-\\u001F]", " ") turns a form feed
    # into a space on the way out - so this check fails every multi-page document until
    # the writer lands the separator. It is a format check with a known-open finding, not
    # a check that is wrong: the ratchet must not count it as passing, and must not
    # silently drop it either.
    n_pages = len(ocr_pages if src_from_ocr else pages)
    # Counted in the RAW file, not in _txt_lines: a separator that sits on a line of its
    # own strips to nothing and the reader above drops it, so counting there would report
    # zero marks on a file that carries every one of them.
    try:
        with open(txt_path, encoding="utf-8", errors="replace") as f:
            marks = f.read().count(PAGE_BREAK)
    except OSError:
        marks = txt_text.count(PAGE_BREAK)
    c["t11_page_breaks"] = (max(n_pages - 1, 0), marks,
                            marks == max(n_pages - 1, 0), n_pages > 1)

    # ---- t12 word invention ------------------------------------------------
    # t01 counts lost words. Nothing counted words the writer ADDED, and the corpus has a
    # real one: 38_faux_bold_italic_synthesised writes its subtitle twice, and every
    # check passes because a duplicated word is not a lost word, the line count moves by
    # one and the columns still fit.
    #
    # The gate is CHARACTERS, not words. A stamp that reads "PAID" has one word, and any
    # comparison over one word is a comparison over nothing: the first OCR difference
    # invents a word and the check condemns a document it cannot judge. Below the gate
    # this check abstains and says so, which is the whole point of publishing applicable
    # beside total.
    #
    # THE UNIT IS THE CHARACTER, NOT THE TOKEN - and this is a measurement, not a
    # preference. A word multiset difference cannot tell an INVENTED word from a word the
    # writer merely cut in a different place, because the two sides do not agree on where
    # words end: the source is a glyph walk of the page and the .txt is a writer's own line
    # model, so a letter-spaced pincode ("5 7 0 0 0 5" on the page, "570 005" in the .txt),
    # a footnote digit the page draws as a superscript and the .txt welds to the word before
    # it ("incorrectly.2"), a curved seal drawn glyph by glyph, an RTL cell whose number the
    # two sides read in opposite orders - every one of those is a word the token comparison
    # calls invented and a reader calls faithful.
    #
    # Measured 25 Nov 2026, on the 8 documents t12 failed: 55 invented tokens. On 5 of them
    # the .txt carries EXACTLY the page's non-space character multiset - 0 extra, 0 missing -
    # so not one character was invented; on 39_small_caps_letter_spacing the whitespace-
    # stripped .txt is the source string character for character. All 55 token differences
    # are boundary differences.
    #
    # What the character count still catches, and a "is this token a substring of the
    # source" test would not, is MULTIPLICITY: a line the writer emits twice doubles its
    # characters, which is the fault this check was built for (38_faux_bold_italic_
    # synthesised writes its subtitle twice). A token test forgives it; a character count
    # cannot.
    #
    # It is strictly weaker than the token count, so it cannot fail a document the token
    # count passes: equal token multisets imply equal non-space character multisets, because
    # a token is a maximal run of non-space characters. The change can only clear documents.
    invented_chars = 0
    if len(src_text) >= WORD_INVENTION_MIN_CHARS:
        # Whitespace is the one thing the two sides are allowed to disagree about - it is
        # where a word boundary sits, which is the question this check does not ask. Case is
        # NOT folded here, unlike the token comparison: a case change moves no character, so
        # it was never this count's subject, and folding it would make "APPROVED" forgive a
        # writer that dropped it.
        src_c = Counter(ch for ch in src_text if not ch.isspace())
        txt_c = Counter(ch for ch in txt_text if not ch.isspace())
        surplus = txt_c - src_c
        invented_chars = sum(surplus.values())
        # A TICK IS A DRAWN PATH, NOT A CHARACTER THE PAGE'S TEXT LAYER HOLDS. Forgive a
        # surplus tick glyph only up to the number of small stroked marks the page actually
        # drew inside a checkbox. It can only lower this count (see _drawn_mark_budget).
        budget = _drawn_mark_budget(src_pdf)
        if budget > 0 and invented_chars > 0:
            forgiven = 0
            for ch in ("X", "\u2713", "\u2714"):
                n = surplus.get(ch, 0)
                if n <= 0:
                    continue
                take = min(n, budget - forgiven)
                forgiven += take
            invented_chars = max(0, invented_chars - forgiven)
        # A CHARACTER THE SOURCE CENSUS HOLDS AS A CONTROL CODE IS NOT A CHARACTER THE
        # WRITER INVENTED.
        #
        # Measured 23 Dec on eq-matrix-05: the source census holds U+0015 once and U+0014
        # once, and the .txt holds one more '[' and one more ']' than the census does -
        # surplus 2, which failed the document. The source line reads '\x15 \x14x' where the
        # .txt line reads '[      ]': the PDF's code 0x15 IS ']' and 0x14 IS '[', and PyMuPDF
        # returns the raw control code because the face's CMap does not name them. The writer
        # decodes them to the characters it draws, so the .txt is the more faithful of the two
        # sides and this check was charging it for the source's own decoding gap.
        #
        # t01 ALREADY STATES THIS PRINCIPLE for the same character: "A CONTROL CHARACTER ...
        # it is not text a reader lost". t12 counted them, because it censuses every non-space
        # character. So the budget is the number of control codes the page actually drew, and
        # it is spent only on NON-ALPHANUMERIC surplus - a decoding gap from an unnamed code
        # lands on a bracket or a symbol, never on a letter, so a writer that invents a letter
        # is still charged for it. Bounded, and it can only LOWER this count, exactly like the
        # tick budget above it.
        ctrl = sum(1 for ch in src_text if (ord(ch) < 32 or ord(ch) == 127) and not ch.isspace())
        if ctrl > 0 and invented_chars > 0:
            forgiven = 0
            for ch in sorted(surplus):
                if ch.isalnum():
                    continue
                n = surplus.get(ch, 0)
                if n <= 0:
                    continue
                take = min(n, ctrl - forgiven)
                forgiven += take
                if forgiven >= ctrl:
                    break
            invented_chars = max(0, invented_chars - forgiven)
    c["t12_word_invention"] = (len(src_text), invented_chars,
                               invented_chars == 0,
                               len(src_text) >= WORD_INVENTION_MIN_CHARS)

    # ---- t13 amount columns ------------------------------------------------
    # A money column is right-aligned: the digits' RIGHT edge is what lines up, because
    # that is where the decimal point sits and that is how a reader compares 9.50 with
    # 1,240.00. A writer that pads on the left instead produces a column whose left edges
    # line up and whose decimal points do not, and every amount in it has to be re-read
    # digit by digit.
    #
    # Zero tolerance, because the fault is exact: two amounts in one column either end at
    # the same character column or they do not. A tolerance would let a column drift by
    # the amount that makes it unreadable.
    #
    # The unit is the COLUMN, not the line. One number at the end of a line is not a
    # column and cannot be mis-aligned; three or more sharing an edge is a column, and
    # the check reports how many columns there were and how many of them were
    # right-aligned.
    # The SOURCE decides which rows form a right-aligned amount column; the .txt is then
    # judged on exactly those rows. A column of amounts that the page itself left-aligns
    # is not a fault in the .txt, and a check that condemns it is a check measuring the
    # page, not the writer. This is the same split every other check here makes: the
    # source names the population, the .txt is what gets judged.
    # Every amount the page ends a line with, IN THE ORDER THE PAGE DRAWS THEM. The order
    # matters and it did not used to be kept: see the occurrence match below.
    src_occ = []          # [(token, end_col)] in source reading order
    if mid:
        for pg in pages:
            # ROW-MAJOR, BECAUSE THAT IS THE ORDER THE .txt CARRIES THEM IN.
            # The k-th occurrence of a figure in the source is paired with the k-th in the
            # .txt, so the two sides must be read in the same order. A page with cells used
            # to reach the .txt one cell after another - down the left column, then down the
            # next - and the source's own line order agreed with that by accident. The row
            # format writes a row at a time, so the source is read a row at a time too.
            for ln in sorted(pg["lines"], key=lambda l: (l["by"], l["x"])):
                if not ln.get("upright", True):
                    continue
                span = _amount_at_end(ln["text"])
                if not span:
                    continue
                token = ln["text"][span[0]:span[1]]
                src_occ.append((token, round(ln["x"] / mid) + span[1]))
    src_cols = {}
    for token, end_col in src_occ:
        src_cols.setdefault(end_col, []).append(token)
    right_src = {k: v for k, v in src_cols.items() if len(v) >= AMOUNT_MIN_ROWS}
    # Where each amount token ended in the .txt. Keyed by the TOKEN and not by the line,
    # because the source's line carries characters the .txt does not - the declaration
    # puts U+0000 in front of a table cell - and a lookup by line text then finds nothing
    # and reports every column as unaligned.
    # EVERY AMOUNT ON THE LINE, IN ORDER - not only the one that ends it.
    # A row of a ledger is one line now: "04-04-2025  Invoice ...  64,280.00   1,48,490.55".
    # The Debit figure is no longer at the end of its line because the Balance column is,
    # so _amount_at_end found 2 of the 4 amount columns on 16_right_aligned_amounts_txtpos
    # and the check condemned a ledger whose columns are exactly right. What t13 asks is
    # whether the rows of ONE column agree with each other, and that question is the same
    # whether the figure is the last thing on its line or the third of four.
    txt_ends = {}
    for ln in lines:
        for tok, end in _amounts_in(ln):
            txt_ends.setdefault(tok, []).append(end)
    # MATCH THE OCCURRENCE, NOT THE TOKEN. This used to look a token up and always take
    # got[0], the FIRST place that token ended in the .txt. On an invoice the CGST and SGST
    # columns routinely hold the SAME values, so one token ended in two columns and both
    # source columns read the same first position: the second column was judged against the
    # first one's position and passed for the wrong reason. Measured on
    # gst-invoice-3line-items - 2,497.50 / 1,053.00 / 12,825.00 / 9,652.50 / 26,601.75 each
    # occur twice, ending at 109 and at 120, and the SGST column was checked against 109.
    #
    # The k-th source occurrence of a token is matched to the k-th .txt occurrence of it,
    # walking the source in the order the page draws its lines. That is the pairing a reader
    # makes, and it needs no assumption about which column a .txt line belongs to.
    used = {}
    src_end = []          # parallel to src_occ: where that occurrence ended, or None
    for tok, _ec in src_occ:
        got = txt_ends.get(tok)
        if not got:
            src_end.append(None)      # the amount is not in the .txt at all: t01's finding
            continue
        k = used.get(tok, 0)
        used[tok] = k + 1
        src_end.append(got[k] if k < len(got) else None)
    col_ends = {}
    for (tok, ec), end in zip(src_occ, src_end):
        col_ends.setdefault(ec, []).append(end)
    preserved = 0
    for end_col, tokens in right_src.items():
        ends = []
        ok = True
        for e in col_ends.get(end_col, []):
            if e is None:
                ok = False
                break
            ends.append(e)
        # Zero tolerance, WITHIN the column: the amounts either end at one character
        # column or they do not. The column's absolute offset is not compared to the
        # source's - the writer's ruler is t02's question and it is a constant shift, not
        # a mis-alignment. What is compared is whether the rows of one column still agree
        # with each other, which is the property a reader uses to compare 9.50 with
        # 1,240.00 and the property a left-padding writer destroys.
        if ok and len(set(ends)) == 1:
            preserved += 1
    c["t13_amount_columns"] = (len(right_src), preserved,
                               preserved == len(right_src), len(right_src) > 0)

    # NO RULER, NO POSITION VERDICT. A source read from an OCR sidecar carries words and
    # counts and no columns, so the four position checks are not judged on such a document
    # however confident their arithmetic looked - they abstain, which the row reports.
    if src_from_ocr:
        for cid in POSITION_CHECKS:
            if cid in c:
                s0, t0, _ok, _ap = c[cid]
                c[cid] = (s0, t0, True, False)
    return c


def all_check_ids():
    return list(CHECKS)


def main(argv):
    if "--list-checks" in argv:
        for cid in CHECKS:
            print("%-24s %s" % (cid, ABOUT.get(cid, "")))
        return 0

    args = [a for a in argv[1:] if not a.startswith("--")]
    if len(args) < 2:
        print("usage: verify_txt.py <source.pdf> <output.txt> [--json out.json]")
        return 2
    src, txt = args[0], args[1]
    for p in (src, txt):
        if not os.path.isfile(p):
            print("could not run: no such file: %s" % p)
            return 2

    try:
        checks = compare(src, txt)
    except Exception as e:
        print("could not run: %s" % e)
        return 2

    judged = [cid for cid in CHECKS if checks[cid][3]]
    abstained = [cid for cid in CHECKS if not checks[cid][3]]
    failed = [cid for cid in judged if not checks[cid][2]]
    passed = len(judged) - len(failed)
    # The line says three numbers, not two. "10/12" would let a document that exercised
    # ten of twelve checks read exactly like one that exercised all twelve, and the
    # difference between those two documents is the whole of measurement integrity.
    #
    # A DOCUMENT NO CHECK COULD JUDGE IS NOT A PASS. Measured 05 Dec on the 8 scanned
    # documents (hand-note-*, scan-*): the PDF has zero extractable text, the .txt is 0
    # bytes, and this line printed "0/12 applicable, 0 passed, 12 abstained  PASS".
    # Nothing was measured on them, so they are not clean - and PASS is a claim that
    # something was. The three numbers above already say it; the word must not deny them.
    verdict = "FAIL" if failed else ("PASS" if judged else "NOT MEASURED")
    print("%-40s %d/%d applicable, %d passed, %d abstained  %s"
          % (os.path.basename(txt)[:40], len(judged), len(CHECKS), passed,
             len(abstained), verdict))
    for cid in failed:
        s, t, _ok, _a = checks[cid]
        print("    %-26s source=%-10s txt=%s" % (cid, s, t))
    # AN ABSTENTION IS SAID OUT LOUD, AND SO IS THE COVERAGE IT WAS TAKEN ON.
    # t02 abstaining because it could see only a corner of the page is a fact about this
    # document, and a run that reported only the failures would let it read as a document
    # with nothing wrong - the same shape of silence the counts on the line above exist to
    # prevent. Every t02 abstention is printed, with its reason; a PASS is not printed
    # because the line above already carries it.
    if _LAST_T02 and _LAST_T02.get("verdict") == "abstain":
        print("    %-26s ABSTAINED (coverage %.1f %%, %d pairs): %s"
              % ("t02_position", _LAST_T02.get("coverage_pct") or 0.0,
                 _LAST_T02.get("pairs") or 0, _LAST_T02.get("reason", "")))

    if "--json" in argv:
        # The same shape verify_google.py writes, down to the key names. record.py,
        # ratchet.py and classify.py already read "checks" with a "source" and a
        # "render" in each, and a second dialect would mean every one of them needed
        # two code paths. "render" here is the .txt - the name is the one the chain
        # already speaks, not a claim about what kind of file it is.
        out = argv[argv.index("--json") + 1]
        # The run may be told to write into a directory it has not made yet - that is
        # exactly how the .txt half measured nothing for a whole day: restxt/ never existed,
        # so this line raised FileNotFoundError on every document and the half stayed empty.
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)

        with open(out, "w", encoding="utf-8") as f:
            json.dump({
                "document": os.path.splitext(os.path.basename(src))[0],
                "source_file": src,
                "render_file": txt,
                "source": src,
                "render": txt,
                # "passed" counts the checks that JUDGED this document and passed.
                # "total" is the size of the verifier, not of this document's
                # examination, and "applicable" is the bridge between them. A document
                # whose checks abstained is not a document that passed them.
                "passed": passed,
                "applicable": len(judged),
                "total": len(CHECKS),
                "abstained": abstained,
                "ok": not failed,
                "failed": sorted(failed),
                "checks": {cid: {"source": checks[cid][0], "render": checks[cid][1],
                                 "ok": bool(checks[cid][2]),
                                 "applicable": bool(checks[cid][3])}
                           for cid in CHECKS},
                # Which checks asked their question on THIS document, and the glyph
                # truth the source side was read through. A source count of 0 is a
                # document that could not exercise the check, and a score that does not
                # say how many of those it contains is a score with a silent denominator.
                "applicability": {cid: bool(checks[cid][3]) for cid in CHECKS},
                "glyph_truth": dict(_LAST_TRUTH),
                # t02 BESIDE ITS TUPLE, NOT INSIDE IT. The check's own entry above stays
                # (pairs, share, ok, applicable) - four values, the shape every caller and
                # test unpacks - and this carries what a share cannot: how much of the
                # page those pairs were drawn from, the fitted ruler, and the verdict with
                # its reason. Without the coverage a PASS on 3 pairs of 200 cells and a
                # PASS on 400 pairs of 420 cells are the same row.
                "t02": dict(_LAST_T02),
            }, f, indent=2)

    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
