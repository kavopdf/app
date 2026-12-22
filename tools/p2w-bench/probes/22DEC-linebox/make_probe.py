#!/usr/bin/env python3
"""Build the 22 Dec line-box probe from an engine-produced .docx.

The construct: the writer emits body paragraphs with `w:line="13" w:lineRule="exact"`, a 13-twip line
box that contributes nothing to placement, because every line is placed by its own absolute `w:before`.
LibreOffice honours `exact`. Google does not - it lays its own 1.18 em box (GOOGLE_LINE_EM in
DocxWriter) - so the baseline of every such line sits 1.18*size below where the page drew it, and the
error accumulates down the page.

The repair is a pure translation: grow the declared box to Google's own 1.18 em and take the same number
of twips back off the gap that places the line. On a renderer that honours `exact` the two cancel, so
LibreOffice does not move. Measured 22 Dec in Google: 415_inline_images 40/42 -> 41/42, 18_displacement
cleared, LO 41/42 both arms.

Usage: python3 make_probe.py <engine.docx> <out.docx>
"""
import re, sys, zipfile

GOOGLE_LINE_EM = 1.18   # DocxWriter's own constant; Google's line box as a multiple of the font size


def build(src, dst):
    zin = zipfile.ZipFile(src)
    items = {n: zin.read(n) for n in zin.namelist()}
    x = items['word/document.xml'].decode('utf8')
    before = x

    # 1. the page's first line is placed by w:pgMar w:top, so the page top takes the same translation
    m = re.search(r'<w:pgMar\b[^>]*w:top="(\d+)"', x)
    # the ascent the box adds, for the first paragraph's own size
    first_sz = re.search(r'<w:sz w:val="(\d+)"/>', x)
    sz_pt = int(first_sz.group(1)) / 2.0 if first_sz else 11.0
    target = int(round(GOOGLE_LINE_EM * sz_pt * 20))
    old = 13
    d = target - old
    if m:
        top = int(m.group(1))
        x = x[:m.start(1)] + str(top - d) + x[m.end(1):]

    # 2. every zero line box becomes the box Google actually lays
    x = re.sub(r'(<w:spacing[^>]*?)w:line="%d"( w:lineRule="exact")' % old,
               r'\1w:line="%d"\2' % target, x)

    # 3. every gap that places a line after the first gives the box's growth back
    def give_back(mm):
        return 'w:before="%d"' % max(0, int(mm.group(1)) - d)
    x = re.sub(r'w:before="(\d+)"', give_back, x)

    assert x != before, 'nothing changed - is this an engine .docx with zero line boxes?'
    items['word/document.xml'] = x.encode('utf8')
    zout = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
    for n, b in items.items():
        zout.writestr(n, b)
    zout.close()


if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2])
