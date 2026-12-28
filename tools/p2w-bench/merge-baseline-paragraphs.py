#!/usr/bin/env python3
"""merge-baseline-paragraphs.py - one paragraph per baseline, instead of one per fragment.

THE DEFECT

`DocxWriter` reconstructs a PDF page as a sequence of paragraphs and gives each one a
COLLAPSED line height - `w:spacing w:line="13" w:lineRule="exact"`, 0.65 pt - because the
vertical geometry is carried by `w:before`, not by the line box. LibreOffice and Word honour
`exact` and lay the paragraph at 0.65 pt, so the page comes out the height the PDF drew.

Google Docs does not implement `exact`. It lays every paragraph at its own line box, which is
~1.28 x the run's font size - 13.44 pt on a 10.5 pt run. A page whose text the PDF drew as FOUR
baselines, but which the writer emitted as 22 fragments, therefore costs Google 22 line boxes
where the page has room for 4.

MEASURED 18 DEC 2026 on `eq-matrix-05`, one Drive round trip per variant, documented route
(platform upload -> GOOGLEDRIVE_CREATE_FILE google-apps.document ->
GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE pdf -> PyMuPDF page count):

    HEAD                                    2 pages   (store: 2, control reproduces)
    same-baseline fragments merged          1 page    last-page ink bottom 766.2 pt of 842

Both files carry the identical 560 characters and 36 `wp:anchor` drawings - the merge is
content-lossless. Body paragraphs 25 -> 9.

WHY A POST-PROCESSOR AND NOT AN ENGINE CHANGE

The finding that proved this measured it as a pure `.docx` edit, so the renderer is the only
variable. Doing it here keeps that property and keeps the engine untouched - the same reason
`merge-anchor-carriers.py` exists.

THE GATE, AND WHY IT IS TIGHT

A naive "the next paragraph starts on this line" test is catastrophic: an ordinary document's
consecutive paragraphs have `w:line="240" exact` (12 pt) against a 10.5 pt run, and
`before + line` (240) is under `1.2 x 10.5 pt` (252 tw), so every body paragraph in the corpus
would be merged into one. The gate therefore requires ALL of:

  1. `w:lineRule="exact"`             - a collapsed line, not a normal one
  2. `w:line < 0.5 x natural`         - the line box is at most half the font's own height,
                                        i.e. the paragraph was written to take no vertical room
  3. `w:before + w:line < natural`    - the paragraph STARTS on the line the previous one is on

where `natural` = 1.2 x max(`w:sz`) in twips. Conditions 1 and 2 are what make it fire only on
the construct Google ignores; condition 3 is what makes it a same-baseline merge rather than a
vertical join.

WHAT IT DOES

Walks each consecutive run of body-level `<w:p>` that qualify, and moves every run of the 2nd..Nth
into the first, in document order. The first paragraph keeps its own `w:before` and takes the
group's TOTAL advance as its `w:line`, so LibreOffice - which honours `exact` - still lays the
group over exactly the vertical extent it laid before.

DRAWINGS ARE NEVER MOVED ACROSS. A paragraph carrying a `wp:anchor` ends a group: an anchored
box's host paragraph is what Google bills for it, and moving the host is a different change.

    python3 tools/p2w-bench/merge-baseline-paragraphs.py <docx-dir> [--dry-run] [--only NAME]
"""
import os
import shutil
import sys
import zipfile

from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
WP = "{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}"

DOCXML = "word/document.xml"


def _spacing(p):
    sp = p.find(W + "pPr/" + W + "spacing")
    if sp is None:
        return None
    before = int(sp.get(W + "before") or 0)
    line = int(sp.get(W + "line") or 0)
    rule = sp.get(W + "lineRule")
    return sp, before, line, rule


def _natural_tw(p):
    """1.2 x the largest run size in the paragraph, in twips. sz is half-points."""
    szs = [int(r.get(W + "val")) for r in p.iter(W + "sz") if (r.get(W + "val") or "").isdigit()]
    mx = max(szs) if szs else 22  # 11 pt, the docDefaults size
    return int((mx / 2.0) * 20 * 1.2)


def _has_anchor(p):
    return p.find(".//" + WP + "anchor") is not None


def _collapsed_line(p):
    """True when this paragraph was written to take no vertical room (a collapsed line box).

    This is the HEAD test. It must NOT require the same-line test: a group's first paragraph
    carries the gap from the line above it in `w:before`, so its `before + line` is legitimately
    larger than one line. Measured on `eq-matrix-05`: its `[ ]` head declares `before=286` against
    a 252-twip line, so a head test that included the same-line condition rejected every group
    and the merge fired zero times on the one document it was built for.
    """
    s = _spacing(p)
    if s is None:
        return False
    sp, before, line, rule = s
    if rule != "exact":
        return False
    return line < 0.5 * _natural_tw(p)


def _continues(p, head=None):
    """True when this paragraph STARTS on the line the previous one is standing on.

    The ratio gate is 0.75, not 1.0: measured 28 Dec (hoist v5), a fragment at 0.778-0.944 of
    its natural line is the NEXT PDF line, not a same-baseline fragment, and merging it makes
    the merged paragraph wrap in LibreOffice - eq-inline-01's three fragments at 0.778/0.829
    dragged a second line of prose into the head and drifted the flow 56.8 pt (share@5px
    33.09 -> 47.57).

    AND A FRAGMENT THAT CARRIES THE HEAD'S OWN `w:before` IS A CONTINUATION OF THE SAME BLOCK.
    The writer gave the head and the fragment the same gap above them - measured 28 Dec on
    65_two_col_full_width_figure_caption (head before 192, fragment before 192, line 12) and
    66_two_col_footnotes_bottom (189/189, 201/201, 189/189) - where eq-inline-01's fragments
    all carry before 183 against heads of 245/258/437. Dropping the merge on 65_two_col cost
    it `23_line_pitch` in Google (34/42 -> 33/42); the same-before clause keeps that merge and
    leaves eq-inline-01's three out.
    """
    if not _collapsed_line(p):
        return False
    sp, before, line, _rule = _spacing(p)
    if before + line < 0.75 * _natural_tw(p):
        return True
    if head is not None and before + line < _natural_tw(p):
        h = _spacing(head)
        if h is not None and before == h[1]:
            return True
    return False


def merge_docx(path, dry_run=False):
    zin = zipfile.ZipFile(path)
    try:
        xml = zin.read(DOCXML)
    except KeyError:
        zin.close()
        return 0
    root = etree.fromstring(xml)
    body = root.find(W + "body")
    if body is None:
        zin.close()
        return 0

    kids = list(body)
    groups, i = [], 0
    while i < len(kids):
        k = kids[i]
        if etree.QName(k).localname != "p" or _has_anchor(k) or not _collapsed_line(k):
            groups.append([k])
            i += 1
            continue
        grp = [k]
        i += 1
        while i < len(kids):
            n = kids[i]
            if etree.QName(n).localname != "p" or _has_anchor(n) or not _continues(n, grp[0]):
                break
            grp.append(n)
            i += 1
        groups.append(grp)

    merges = 0
    for grp in groups:
        if len(grp) < 2:
            continue
        head = grp[0]
        sp, before, line, _rule = _spacing(head)
        total = sum((_spacing(x)[1] + _spacing(x)[2]) for x in grp)
        sp.set(W + "before", str(before))
        sp.set(W + "line", str(max(1, total - before)))
        sp.set(W + "lineRule", "exact")
        for x in grp[1:]:
            for ch in list(x):
                if etree.QName(ch).localname == "pPr":
                    continue
                head.append(ch)
            # The emptied paragraph must LEAVE the body. Moving the runs alone leaves an empty
            # `<w:p>` behind, and an empty paragraph is a line box Google bills - measured on
            # `eq-matrix-05`: body 28 children in, 28 out, 560 characters both, and the render
            # unchanged at 2 pages, because the merge had moved every run and removed nothing.
            body.remove(x)
        merges += 1

    if merges == 0:
        zin.close()
        return 0
    if dry_run:
        zin.close()
        return merges

    new_xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    out = path + ".merged"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = new_xml if item.filename == DOCXML else zin.read(item.filename)
            zout.writestr(item, data)
    zin.close()
    shutil.move(out, path)
    return merges


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    target = argv[1]
    dry = "--dry-run" in argv
    only = None
    if "--only" in argv:
        only = argv[argv.index("--only") + 1]

    names = []
    if os.path.isdir(target):
        names = sorted(f for f in os.listdir(target) if f.endswith(".docx") and not f.startswith("~$"))
        if only:
            names = [n for n in names if only in n]
        paths = [os.path.join(target, n) for n in names]
    else:
        paths = [target]

    total_docs = total_merges = 0
    for p in paths:
        try:
            m = merge_docx(p, dry_run=dry)
        except Exception as e:  # a malformed file must not stop the sweep
            print("  SKIP %s: %s" % (os.path.basename(p), e))
            continue
        if m:
            total_docs += 1
            total_merges += m
            print("  %-52s %3d merge(s)" % (os.path.basename(p), m))
    print("%s: %d document(s), %d merge(s)" % ("dry-run" if dry else "written", total_docs, total_merges))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
