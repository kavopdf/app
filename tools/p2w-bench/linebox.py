#!/usr/bin/env python3
"""linebox.py - raise a paragraph's exact line box to Google's floor, and pay for it out of
`w:before` so that LibreOffice and Word lay the page they always laid.

WHY THIS EXISTS

  `18_displacement` is the single biggest check in the corpus: 217 of 244 documents fail it in
  Google, and **47 fail nothing else** (`FINDINGS/21DEC-18DISPLACEMENT-IS-47-DOCUMENTS-AND-74-
  PERCENT-ARE-A-ROW-HEIGHT-21DEC-fixer.md`). Clearing it alone would take Google clean from 21 to
  68. Every arm tried against it so far moved a table's gap (`rowgap.py`, closed at corpus scale:
  25 documents worse) or moved a row height (`w:trHeight`, refuted: no document's declaration is
  taller than the source pitch). This pass moves neither.

THE MECHANISM, MEASURED

  The emitter writes each text line as a paragraph with an EXACT line box:

      <w:spacing w:before="387" w:after="0" w:line="13" w:lineRule="exact"/>

  i.e. the box is a residual and `before + line` is the source baseline pitch. LibreOffice and
  Word honour `w:line` exactly, so the baseline lands where the page drew it. **Google charges the
  box a floor of 1.15 x the font size and pushes everything below it down by the difference.**

  Measured 21 Dec 2026, `415_inline_images`, one live Google render per arm, `dy.py`:

      arm                      line 1 dy    line 2 dy    18_displacement
      control (the tree)        +11.68       +23.69      FAIL, 2 of 2 runs out
      this pass                 -0.32        -0.31       PASS, 0 of 2 runs out

  and `verify_google.py --docx` on the same two renders:

      control   41/42 FAIL   18_displacement
      this pass 42/42 PASS

  The rendered pitch between the two lines went 32.01 pt -> 20.01 pt against a source pitch of
  20.00 pt: Google laid the 0.65 pt box as 12.66 pt, which is 1.15 x 11 pt, the same factor that
  produces 12.65 pt for an 11 pt Arial line. That is where `F_FACTOR` comes from - it is read off
  the render, not assumed.

WHAT THE TRANSFORM IS

  For every paragraph that carries text and whose exact line box `L` is below `F = 11.5 * size_hp`
  twips (1.15 x size in pt, x 20):

      L' = F                      the box Google will not floor
      before' = before - (F - L)  the surplus is paid out of the gap above

  `before' + L' == before + L`, so the box's BOTTOM EDGE does not move, and neither does any
  baseline in a renderer that honours `w:line` exactly. Nothing below the paragraph moves. This is
  the whole reason the pass is LO-safe by construction, and it is measured rather than trusted.

  A paragraph whose `before` is smaller than the surplus cannot pay it: the box would have to start
  above the flow cursor. Two tiers, therefore:

    tier 1  before >= surplus                       always applied
    tier 2  the first text paragraph, before < surplus, AND the source is ONE page
            -> the remainder comes off `w:pgMar/@w:top`

  Tier 2 is limited to single-page documents on purpose. On a multi-page document the top margin is
  a SECTION property: taking the debt off it moves every page up, and only page 1 has a paragraph
  that pays it back. A multi-page document gets tier 1 only. `pages` is passed in by the caller
  because a `.docx` does not carry a page count and the source PDF does.

DORMANT BY DEFAULT

  `P2W_LINEBOX=1` turns it on. Unset, every document is byte-identical to the engine's own output,
  `regress.py --check` has nothing to refuse, and landing this file moves no document.

USAGE

    P2W_LINEBOX=1 python3 tools/p2w-bench/linebox.py <docx> [<docx> ...]
    python3 -c "import linebox; print(linebox.apply(d, pages=1))"

    P2W_LINEBOX_TIER2=1   ALSO raise a paragraph whose `before` cannot pay, taking the debt off
                          `w:pgMar/@w:top`. TIER 2 IS REFUTED AT CORPUS SCALE - see
                          `tier2_enabled()`: 29 of 244 LibreOffice documents lose a check against 7
                          that gain one. It is off unless this second switch is set, so
                          `P2W_LINEBOX=1` alone is tier 1 only, which is HEAD's behaviour.
"""
import io
import os
import re
import zipfile

# F_tw = 11.5 * size_halfpoints. Measured, not assumed: Google laid an 11 pt line box at 12.66 pt
# (253 twips) where the declaration was 13 twips. 1.15 * 11 * 20 = 253.
F_FACTOR = 11.5

# ATTEMPT 118, 1 Jan 2027: THE FLOOR IS A FACE PROPERTY, NOT A CONSTANT.
#
# Attempt 117 measured this pass at corpus scale on today's engine (90 of 244 documents, all 90 in
# Google, release p2w-att117-linebox-01jan): 18 documents GAIN a check and 10 LOSE one. Five of the
# ten losers are Indic - 76_devanagari_table (NotoSansDevanagari, 47_margins), script-telugu-03
# (NotoSansTelugu, 34a_span_size_match), script-bengali-02 (NotoSerifBengali), script-devanagari-
# heavy-08 (NotoSerifDevanagari, 25_invisible_text) and script-tamil-01 (NotoSerifTamil,
# 25_invisible_text) - and the mechanism is arithmetic: Google lays those faces at 1.24-1.56 em,
# NOT at the 1.15 the pass assumes, so the box is raised to 1.15 and the surplus is taken out of
# w:before while Google still lays its own bigger box. The paragraph is moved UP by a surplus it
# never needed.
#
# So the floor is per face, and a face with no measured Google box is left alone entirely - a
# paragraph this pass cannot model is a paragraph it must not touch.
#
# Every number below is a Google measurement, quoted from
# FINDINGS/18_dlinebox-em-01-GOOGLE-LINE-BOX-PER-FACE-AND-SIZE-50-CELLS-01JAN-agent.md and the
# 17 Dec per-face probe. A face with no measurement is absent on purpose.
FACE_EM = {
    "Arial": 1.1499,              # Google 03 Dec, 17 Dec, 01 Jan (50 cells)
    "Times New Roman": 1.1499,    # Google 03 Dec, 17 Dec, 13 Dec, 01 Jan
    "Courier New": 1.1328,        # Google 03 Dec, 20 Dec on legal-pleading-us-01
    "DejaVuSans": 1.2153,         # Google 01 Jan; Google substitutes Verdana
    "DejaVuSansMono": 1.2153,     # same row
    "DejaVu-Sans-Mono": 1.2153,   # the hyphenated name the handbook emits, unnormalised
    "DejaVuSerif": 1.2000,        # Google 01 Jan, 13 Dec
    "NotoSerifDevanagari": 1.5550,
    "NotoSansDevanagari": 1.3040,
    "NotoSans": 1.3620,
    "NotoSansTelugu": 1.3520,
    "NotoSansTamil": 1.2400,
    "NotoSerifTamil": 1.5610,
    "NotoSerif": 1.2000,          # Google substitutes ArialMT for this name
    "CMR10": 1.2360,              # Google substitutes OldStandardTT-Regular
}
FACE_EM_ON = os.environ.get("P2W_LINEBOX_FACE", "0") == "1"

P_RE = re.compile(r'<w:p>(?:(?!</w:p>).)*?</w:p>', re.S)
RUN_RE = re.compile(r'<w:r[ >](?:(?!</w:r>).)*?</w:r>', re.S)
RF_RE = re.compile(r'w:ascii="([^"]+)"')
LN_RE = re.compile(r'w:line="(\d+)" w:lineRule="exact"')
BEFORE_RE = re.compile(r'w:before="(\d+)"')
SZ_RE = re.compile(r'<w:sz w:val="(\d+)"/>')
TEXT_RE = re.compile(r'<w:t[ >][^<]*\S')
PGMAR_RE = re.compile(r'<w:pgMar([^>]*)/>')
TOP_RE = re.compile(r'w:top="(-?\d+)"')


def enabled():
    return os.environ.get("P2W_LINEBOX", "0") == "1"


def floor_tw(size_hp):
    """Google's floor for a line of this font size, in twips."""
    return int(round(F_FACTOR * size_hp))


def face_of(paragraph_xml):
    """The face of the paragraph's TALLEST run - the face whose box Google will lay.

    The same rule the engine uses (`DocxWriter.tallestFace`): the paragraph is one line, but its
    runs may carry different faces, and the box belongs to the tallest. Returns None when the
    paragraph names no face at all, which the caller must treat as 'not measured'.
    """
    best, face = -1, None
    for m in RUN_RE.finditer(paragraph_xml):
        r = m.group(0)
        szs = [int(s) for s in SZ_RE.findall(r)]
        if not szs:
            continue
        sz = max(szs)
        fm = RF_RE.search(r)
        if sz > best and fm:
            best, face = sz, fm.group(1)
    if face is None:
        fm = RF_RE.search(paragraph_xml)
        face = fm.group(1) if fm else None
    return face


def floor_tw_face(face, size_hp):
    """Google's floor for this face at this size, or None when the face is not measured."""
    em = FACE_EM.get(face or "")
    if em is None:
        return None
    return int(round(em * 10.0 * size_hp))


def tier2_enabled():
    """Tier 2 is a SECOND switch, off even when the pass is on.

    MEASURED 22 DEC 2026, FULL CORPUS, AND IT IS WHY THIS SWITCH EXISTS. With tier 2 on,
    LibreOffice was rendered twice for all 244 documents and scored by `verify_google.py`: **29 of
    244 documents LOSE a check and 7 gain one - a net -29.** The losses are not rounding:
    `table-with-rotated-header` 47 -> 45 (`18_displacement`, `46_text_crossing_rule`, 121
    paragraphs), `23_timetable_grid_txtpos` 47 -> 45, `legal-lineno-table-04` 44 -> 42,
    `newsletter-3col-header-footer` 39 -> 37, `08_two_overlapping_stamps` 40 -> 38.

    Tier 1 alone is HEAD's behaviour and is unchanged by that number: this switch makes
    `P2W_LINEBOX=1` behave exactly as it did before the tier-2 code existed, so a dormant tool is
    never more dangerous than the one it replaces. The extension stays available, and stays
    measurable, without being a change any existing caller gets.
    """
    return os.environ.get("P2W_LINEBOX_TIER2", "0") == "1"


def transform(xml, pages=None, tier2=None):
    """Returns (new_xml, n_changed, debt_tw).

    `pages` is the SOURCE page count; tier 2 (the top-margin debt) runs only when it is exactly 1.
    None means unknown, and unknown is treated as multi-page: no margin is touched.
    `tier2` defaults to `tier2_enabled()`; passing False gives HEAD's tier-1-only behaviour.
    """
    if tier2 is None:
        tier2 = tier2_enabled()
    edits = []
    # THE DEBT IS ACCUMULATED IN THE LOOP, NOT INITIALISED AFTER IT.
    #
    # Measured 22 Dec 2026: `debt` was assigned 0 AFTER the loop and never incremented, so the
    # `if debt > 0` block below was unreachable and the tier 2 the docstring describes did not
    # exist. The pass therefore did nothing to the first text paragraph of every document and to
    # every paragraph with `before="0"` - which is why the arm read "not landable" rather than
    # "measured": it was inert on the construct it was written for. Corpus census on the tree's
    # own build: 7345 paragraphs in 112 of 244 documents carry a box below the floor, and the
    # tier-1 guard alone reached 1 paragraph of `415_inline_images`'s 2.
    debt = 0
    # HOW MUCH TOP MARGIN THERE IS TO PAY WITH, READ BEFORE ANY EDIT.
    #
    # Measured 22 Dec 2026, corpus census: 118 single-page documents fire the pass, and on EIGHT of
    # them the tier-2 debt exceeds `w:pgMar/@w:top` outright - `eq-matrix-05` wants 10451 tw of
    # payment against 1649 tw of margin, `76_devanagari_table` 3753 against 1322,
    # `323_credit_card_statement` 886 against 390, and `15_stamp_on_scanned_page` /
    # `401_trifold_brochure` / `itr-computation-with-slab-table` have `w:top="0"` and no margin at
    # all. Without a ceiling the payment is clamped at 0 and the unpayable surplus is passed on to
    # everything below the paragraph - the exact failure the tier-1 comment above records for
    # `script-devanagari-heavy-08` (1.69 -> 93.04), reintroduced through the tier-2 door.
    #
    # A CEILING IS SAFE TO APPLY PARTIALLY. The top reduction cancels for EVERY line below it, so
    # accepting a paragraph and refusing a later one leaves the accepted ones where they were and
    # the refused ones where they were: nothing moves either way. Only an accepted paragraph whose
    # payment cannot be made moves anything.
    margin = 0
    if tier2 and pages == 1:
        _pm = PGMAR_RE.search(xml)
        _tm = TOP_RE.search(_pm.group(1)) if _pm else None
        if _tm:
            margin = max(0, int(_tm.group(1)))
    for m in P_RE.finditer(xml):
        body = m.group(0)
        lm = LN_RE.search(body)
        if not lm:
            continue
        # Only a paragraph that carries text. The writer's hairline spacers and the
        # anchored-drawing paragraphs carry a w:sz="2" mark and no w:t, and their box is not a line.
        if not TEXT_RE.search(body):
            continue
        szs = [int(s) for s in SZ_RE.findall(body)]
        if not szs:
            continue
        if FACE_EM_ON:
            F = floor_tw_face(face_of(body), max(szs))
            if F is None:
                # A face Google's box was never measured for is a paragraph this pass cannot
                # model, and a paragraph it cannot model is one it must not touch.
                continue
        else:
            F = floor_tw(max(szs))
        L = int(lm.group(1))
        if L >= F:
            continue
        surplus = F - L
        bm = BEFORE_RE.search(body)
        before = int(bm.group(1)) if bm else 0
        # A PARAGRAPH THAT CANNOT PAY IS LEFT COMPLETELY ALONE.
        #
        # MEASURED 21 DEC, corpus-wide, and it is the whole of the arm's first failure. The earlier
        # form raised the box unconditionally and clamped the payment at whatever `before` held, so a
        # paragraph with `before="0"` (every tightly-set body line, and the whole of the Indic
        # scripts) kept the bigger box and passed the surplus on to everything below it:
        # `script-devanagari-heavy-08` 1.69 -> 93.04, `script-telugu-03` 3.67 -> 80.54,
        # `413_tagged_pdf_actualtext` 0.38 -> 98.63. Raising a box that cannot be paid for is a move,
        # and this pass is only allowed to make a move that cancels.
        new = body[:lm.start(1)] + str(F) + body[lm.end(1):]
        if before >= surplus:
            bm2 = BEFORE_RE.search(new)
            new = new[:bm2.start(1)] + str(before - surplus) + new[bm2.end(1):]
        elif tier2 and pages == 1:
            # TIER 2, AND IT WAS DEAD CODE UNTIL 22 DEC.
            #
            # The docstring has described this tier since the file was written and the code never
            # did it: `debt` was set to 0 after the loop, so this branch had nothing to reach. A
            # paragraph whose `before` cannot pay is raised anyway and the surplus is added to a
            # debt that is taken off `w:pgMar/@w:top` at the end.
            #
            # WHY A TOP-MARGIN PAYMENT CANCELS EVERY LINE AND NOT JUST THE FIRST. The engine
            # places line n at  top + sum(before_i + line_i) - 0.2*line_n  (LINE_BASE = 0.8: the
            # baseline sits 0.8 of the box below its top, and the box's full height is the
            # advance). Raising k boxes by sum(D) adds sum(D) to the flow and taking sum(D) off
            # the top removes it again, for EVERY n - so the document does not move, and the only
            # residual is the -0.2*line_n term, which is bounded by 0.23*size pt per line and
            # never accumulates. Measured, LibreOffice, 324_loan_amortisation_schedule, 1490
            # paragraphs changed over 6 pages: dmin -2.80, dmax +0.00, no drift down the document.
            #
            # IT IS LIMITED TO ONE-PAGE SOURCES because `w:pgMar` is a SECTION property: on a
            # multi-page document the top margin moves every page up while only page 1's
            # paragraphs pay it back. A multi-page document keeps tier 1 only, which is safe but
            # leaves its unpayable lines at their original position.
            debt += surplus
            if debt > margin:
                # IT WOULD OWE MORE THAN THE PAGE HAS. Undo the acceptance and stop taking tier-2
                # paragraphs for this document; tier 1 above is unaffected and already applied.
                debt -= surplus
                continue
        else:
            continue
        edits.append([m.start(), m.end(), new, 0])
    if not edits:
        return xml, 0, 0

    out = []
    pos = 0
    for s, e, new, _rest in edits:
        out.append(xml[pos:s])
        out.append(new)
        pos = e
    out.append(xml[pos:])
    xml = "".join(out)

    if debt > 0:
        pm = PGMAR_RE.search(xml)
        tm = TOP_RE.search(pm.group(1)) if pm else None
        if tm:
            top = int(tm.group(1))
            new_top = max(0, top - debt)
            debt -= (top - new_top)
            inner = pm.group(1)[:tm.start(1)] + str(new_top) + pm.group(1)[tm.end(1):]
            xml = xml[:pm.start(1)] + inner + xml[pm.end(1):]
        else:
            debt = 0
    return xml, len(edits), debt


def read_docx(blob):
    z = zipfile.ZipFile(io.BytesIO(blob))
    return {n: z.read(n) for n in z.namelist()}


def write_docx(path, items):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for n, data in items.items():
            z.writestr(n, data)
    with open(path, "wb") as f:
        f.write(buf.getvalue())


def apply(docx_path, pages=None):
    """Post-pass entry point. Returns the number of paragraphs rewritten.

    Zero when the flag is unset, when no paragraph carries a line box below the floor, or when the
    document cannot be read - a document that cannot be rewritten is still a document, and turning
    it into a missing file is worse than the defect.
    """
    if not enabled():
        return 0
    try:
        with open(docx_path, "rb") as f:
            items = read_docx(f.read())
        key = "word/document.xml"
        if key not in items:
            return 0
        new, n, _debt = transform(items[key].decode("utf-8"), pages=pages)
        if n:
            items[key] = new.encode("utf-8")
            write_docx(docx_path, items)
        return n
    except Exception as e:  # noqa: BLE001 - must not be silent, must not lose the document
        import sys
        sys.stderr.write("linebox pass failed on %s: %s: %s\n"
                         % (os.path.basename(docx_path), type(e).__name__, e))
        return 0


if __name__ == "__main__":
    import sys
    rc = 0
    for p in sys.argv[1:]:
        n = apply(p)
        print("%-50s paragraphs rewritten: %d" % (os.path.basename(p), n))
    sys.exit(rc)


# ---------------------------------------------------------------------------
# ATTEMPT 139, 2 Jan 2027 - THE ROW-DRIVING SUBSET OF THE EXACT-LINE-BOX PASS.
#
# Attempt 129 closed with this as the question it left: the pass measured at corpus scale
# (attempts 117/118) is +18 checks / -10 documents, and the reason it is not landable is the
# blast radius - it rewrites every text paragraph whose box sits below Google's floor, in 112
# of 244 documents, including paragraphs whose box never touches anything.  What has never
# been measured is the pass RESTRICTED TO THE PARAGRAPHS WHOSE BOX ACTUALLY DRIVES A ROW:
#
#   a table cell paragraph whose cell content (sum of before + max(line, floor)) is TALLER
#   than the row's declared w:trHeight.
#
# That is the only place a hairline line box can move a run: a row is laid at
# max(trHeight, tallest cell content), so a cell whose content is under the declaration can
# grow its own box and move nothing, and a cell whose content is over it sets the row height
# and moves everything below.  The transform is the same one (L' = F, before' = before -
# (F - L), so before + line is carried to the twip and no renderer that honours w:line moves),
# with ONE more guard: the paragraph must be able to pay its own surplus out of its own
# w:before.  Tier 2 is never used here - the debt is not touched.
#
# DORMANT BY DEFAULT: P2W_LINEBOX_ROWD=1.  Unset, this file rewrites nothing.
# ---------------------------------------------------------------------------

ROWD_ENABLED = os.environ.get("P2W_LINEBOX_ROWD", "0") == "1"
TR_OPEN_RE = re.compile(r'<w:tr[ >]|</w:tr>')
TRH_RE = re.compile(r'<w:trHeight w:val="(\d+)"')
TC_RE = re.compile(r'<w:tc>.*?</w:tc>', re.S)


def rowd_enabled():
    return os.environ.get("P2W_LINEBOX_ROWD", "0") == "1"


def _tr_spans(xml):
    """Balanced <w:tr>...</w:tr> spans, outermost only (a nested table's rows stay inside
    their outer row and are skipped by the caller's guard)."""
    out = []
    depth = 0
    start = None
    for m in TR_OPEN_RE.finditer(xml):
        if m.group(0) == "</w:tr>":
            depth -= 1
            if depth == 0 and start is not None:
                out.append((start, m.end()))
                start = None
        else:
            if depth == 0:
                start = m.start()
            depth += 1
    return out


def rowdrive_edits(xml):
    """(start, end, new_paragraph_xml) for every cell paragraph whose box drives its row."""
    edits = []
    for ts, te in _tr_spans(xml):
        tr = xml[ts:te]
        hm = TRH_RE.search(tr)
        if not hm:
            continue
        if "<w:tbl>" in tr:
            # A nested table: the cell content model this pass reasons about is not the
            # one the file carries here.  Left alone.
            continue
        trh = int(hm.group(1))
        best_g = -1
        best = []
        for cm in TC_RE.finditer(tr):
            tc = cm.group(0)
            g = 0
            plist = []
            for pm in P_RE.finditer(tc):
                body = pm.group(0)
                lm = LN_RE.search(body)
                if not lm:
                    continue
                if not TEXT_RE.search(body):
                    continue
                szs = [int(s) for s in SZ_RE.findall(body)]
                if not szs:
                    continue
                F = floor_tw_face(face_of(body), max(szs))
                if F is None:
                    F = floor_tw(max(szs))
                L = int(lm.group(1))
                bm = BEFORE_RE.search(body)
                before = int(bm.group(1)) if bm else 0
                g += before + max(L, F)
                if F > L:
                    plist.append((ts + cm.start() + pm.start(), body, L, F, before))
            if g > best_g:
                best_g = g
                best = plist
        if best_g <= trh:
            continue
        for off, body, L, F, before in best:
            surplus = F - L
            if before < surplus:
                continue
            lm = LN_RE.search(body)
            new = body[:lm.start(1)] + str(F) + body[lm.end(1):]
            bm2 = BEFORE_RE.search(new)
            if not bm2:
                continue
            new = new[:bm2.start(1)] + str(before - surplus) + new[bm2.end(1):]
            edits.append((off, off + len(body), new))
    return edits


def transform_rowdrive(xml):
    """Returns (new_xml, n_changed)."""
    edits = rowdrive_edits(xml)
    if not edits:
        return xml, 0
    edits.sort()
    out = []
    pos = 0
    for s, e, new in edits:
        if s < pos:            # overlapping edit: skip, never corrupt the XML
            continue
        out.append(xml[pos:s])
        out.append(new)
        pos = e
    out.append(xml[pos:])
    return "".join(out), len(edits)


def apply_rowdrive(docx_path):
    """Post-pass entry point for the row-driving subset.  Returns paragraphs rewritten."""
    if not rowd_enabled():
        return 0
    try:
        with open(docx_path, "rb") as f:
            items = read_docx(f.read())
        key = "word/document.xml"
        if key not in items:
            return 0
        new, n = transform_rowdrive(items[key].decode("utf-8"))
        if n:
            items[key] = new.encode("utf-8")
            write_docx(docx_path, items)
        return n
    except Exception as e:  # noqa: BLE001
        import sys
        sys.stderr.write("linebox rowdrive pass failed on %s: %s: %s\n"
                         % (os.path.basename(docx_path), type(e).__name__, e))
        return 0
