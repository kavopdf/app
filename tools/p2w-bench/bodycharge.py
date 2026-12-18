#!/usr/bin/env python3
"""bodycharge.py - write Google's own line box into w:line, in the BODY only.

WHAT IT CHANGES. For a body paragraph (not inside a w:tbl, not inside a w:txbxContent) whose
w:spacing declares lineRule="exact", it sets

    w:line = round(1.2207 * max(2.25, size) * 20) tw      (pgcharge.py's measured advance)
    w:before = before - (w:line - old w:line)             (never below 0)

so that

    LibreOffice advance = before + w:line        UNCHANGED, by construction
    Google advance      = before + 1.2207*size   = before + w:line, the declared pitch

WHY THE BODY ONLY. Attempt 4 of 18 Dec (chargeinline) applied this everywhere and the three
refused documents got WORSE inside tables (page bottoms 7-10: 686.6 -> 839.3, 434.4 -> 696.0),
because a w:tc's height is governed by the row's w:trHeight and by the engine's own
writtenRowsTw accounting. The body is the part of that arm that was never measured.

WHY IT CANNOT CLIP. w:line only ever RISES (to the face's own box), and a paragraph whose
w:before cannot pay the increase is skipped rather than made negative.

USAGE
    python3 bodycharge.py --in <dir> --out <dir> [--dry]
"""
import argparse, os, re, shutil, zipfile

EM = 1.2207
FLOOR = 2.25
TW = 20.0


def _sizes(p_xml):
    """Run sizes in half-points, EXCLUDING anything inside a text box."""
    stripped = re.sub(r"<w:txbxContent>.*?</w:txbxContent>", "", p_xml, flags=re.S)
    sz = [int(s) for s in re.findall(r'<w:sz w:val="(\d+)"', stripped)]
    return max(sz) / 2.0 if sz else 10.0


def fix_para(p):
    m = re.search(r'<w:spacing\b[^>]*/>', p)
    if not m:
        return p, False
    tag = m.group(0)
    if 'w:lineRule="exact"' not in tag:
        return p, False
    line_m = re.search(r'w:line="(-?\d+)"', tag)
    if not line_m:
        return p, False
    old_line = int(line_m.group(1))
    size = _sizes(p)
    new_line = int(round(EM * max(FLOOR, size) * TW))
    delta = new_line - old_line
    if delta <= 0:
        return p, False
    before_m = re.search(r'w:before="(-?\d+)"', tag)
    before = int(before_m.group(1)) if before_m else 0
    new_before = before - delta
    if new_before < 0:
        return p, False
    # Two edits in one tag: do them from the RIGHT so the left-hand offsets stay valid.
    # line_m/before_m are offsets INTO the tag, so every edit is shifted by m.start().
    off = m.start()
    edits = []
    if before_m:
        edits.append((off + before_m.start(), off + before_m.end(), 'w:before="%d"' % new_before))
    else:
        edits.append((off, off + len("<w:spacing"),
                      '<w:spacing w:before="%d"' % new_before))
    edits.append((off + line_m.start(), off + line_m.end(), 'w:line="%d"' % new_line))
    out = p
    for s, e, rep in sorted(edits, key=lambda t: t[0], reverse=True):
        out = out[:s] + rep + out[e:]
    if out == p:
        return p, False
    return out, True


def transform(xml):
    """Rewrite body paragraphs. Tables and text boxes are lifted out first and put back."""
    held = []

    def hold(m):
        held.append(m.group(0))
        return "\x00%d\x00" % (len(held) - 1)

    # protect tables and text boxes
    xml2 = re.sub(r"<w:tbl>.*?</w:tbl>", hold, xml, flags=re.S)
    xml2 = re.sub(r"<w:txbxContent>.*?</w:txbxContent>", hold, xml2, flags=re.S)
    n = 0
    out = []
    pos = 0
    for m in re.finditer(r"<w:p[ >].*?</w:p>", xml2, flags=re.S):
        out.append(xml2[pos:m.start()])
        newp, changed = fix_para(m.group(0))
        if changed:
            n += 1
        out.append(newp)
        pos = m.end()
    out.append(xml2[pos:])
    xml3 = "".join(out)

    def back(m):
        return held[int(m.group(1))]

    xml3 = re.sub(r"\x00(\d+)\x00", back, xml3)
    return xml3, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="indir", required=True)
    ap.add_argument("--out", dest="outdir", required=True)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    total = 0
    for name in sorted(os.listdir(a.indir)):
        if not name.endswith(".docx"):
            continue
        src = os.path.join(a.indir, name)
        dst = os.path.join(a.outdir, name)
        with zipfile.ZipFile(src) as z:
            items = [(i, z.read(i.filename)) for i in z.infolist()]
        doc = dict((i.filename, d) for i, d in items)
        xml = doc["word/document.xml"].decode("utf-8")
        new, n = transform(xml)
        total += n
        print("%-50s %5d paragraph(s)" % (name, n))
        if a.dry:
            continue
        doc["word/document.xml"] = new.encode("utf-8")
        with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
            for i, _ in items:
                z.writestr(i, doc[i.filename])
    print("total %d paragraph(s)" % total)


if __name__ == "__main__":
    main()
