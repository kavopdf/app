#!/usr/bin/env python3
"""probe-face-em.py - measure a face's single line height as a multiple of its font size, on this pod.

WHY THIS EXISTS. `DocxWriter.loFaceEm()` is the table the writer's only height-correction arm
(`loAutoDeficitTw`) consults, and it carries six faces. Measured 16 Dec: eight of the nine
documents Google refuses name a face that is NOT in it - Effra, DejaVuSans, Arial, CM10,
Noto-Serif, NotoSerifDevanagari - so the arm returns before it computes a twip on any of them.
The code's own rule is right ("an unmeasured face is not a guessed number"); the defect is that
the faces the corpus uses were never measured. This tool is the measurement.

METHOD, the same one the table's comment describes: two adjacent paragraphs per face, each
`w:line="240" w:lineRule="auto"` with `w:before="0" w:after="0"`, both at `w:sz` 40 (20 pt).
The renderer lays one line of the face; the distance between the two paragraphs' first text
baselines IS that line height. Two paragraphs, not one, so a neighbouring face cannot contaminate
the reading. `em` = measured pitch / 20 pt.

The rendered pitch is read off the PDF's own text blocks, not off the XML, because the whole
question is what the renderer lays.

USAGE
    python3 tools/p2w-bench/probe-face-em.py                    # the default face list
    python3 tools/p2w-bench/probe-face-em.py "DejaVu Sans" Arial
    python3 tools/p2w-bench/probe-face-em.py --json /tmp/em.json

EXIT 0 every face measured | 1 a face could not be measured (named on stderr)
"""
import json
import os
import shutil
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = "/scratch/work/face-em"

DEFAULT_FACES = [
    "Liberation Sans", "Liberation Serif",          # controls: the table already carries these
    "DejaVu Sans", "DejaVu Serif",
    "Arial", "Courier New",
    "Noto Sans", "Noto Serif", "Noto Serif Devanagari", "Noto Sans Devanagari",
    "Times New Roman",
]

SZ = 40          # half-points -> 20 pt
SIZE_PT = SZ / 2.0

CT = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>"""

RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>"""


def para(face, text):
    return ('<w:p><w:pPr><w:snapToGrid w:val="0"/>'
            '<w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" '
            'w:before="0" w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>'
            '<w:r><w:rPr><w:rFonts w:ascii="%s" w:hAnsi="%s" w:cs="%s"/>'
            '<w:sz w:val="%d"/><w:szCs w:val="%d"/></w:rPr>'
            '<w:t xml:space="preserve">%s</w:t></w:r></w:p>' % (face, face, face, SZ, SZ, text))


def build(faces, path):
    body = []
    for i, f in enumerate(faces):
        # a unique marker per paragraph so the two lines of a face can be told apart in the PDF
        body.append(para(f, "F%02dA" % i))
        body.append(para(f, "F%02dB" % i))
    doc = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
           '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
           '<w:body>' + "".join(body) +
           '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
           '<w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0" '
           'w:header="0" w:footer="0" w:gutter="0"/></w:sectPr>'
           '</w:body></w:document>')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CT)
        z.writestr("_rels/.rels", RELS)
        z.writestr("word/document.xml", doc)


def render(docx, outdir):
    os.makedirs(outdir, exist_ok=True)
    r = subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", outdir, docx],
                       capture_output=True, text=True, timeout=180)
    pdf = os.path.join(outdir, os.path.splitext(os.path.basename(docx))[0] + ".pdf")
    if not os.path.exists(pdf):
        raise RuntimeError("no pdf: %s %s" % (r.stdout[-300:], r.stderr[-300:]))
    return pdf


def measure(pdf, faces):
    import pymupdf
    d = pymupdf.open(pdf)
    y = {}
    # WORDS, NOT BLOCKS. A block holds every line between two large gaps, so the first four
    # probe lines arrive as one block and the pair distance cannot be read off it - measured
    # 16 Dec, the first run of this tool reported NOT MEASURED for all eleven faces.
    for page in d:
        for w in page.get_text("words"):
            t = w[4].strip()
            if len(t) == 4 and t[0] == "F" and t[-1] in "AB" and t[1:3].isdigit():
                y[t] = w[1]          # the word's top
    out = {}
    for i, f in enumerate(faces):
        a, bb = y.get("F%02dA" % i), y.get("F%02dB" % i)
        if a is None or bb is None:
            out[f] = None
            continue
        out[f] = round((bb - a) / SIZE_PT, 4)
    d.close()
    return out


def main(argv):
    args = [a for a in argv[1:]]
    jpath = None
    if "--json" in args:
        k = args.index("--json")
        jpath = args[k + 1]
        del args[k:k + 2]
    faces = args or DEFAULT_FACES
    shutil.rmtree(WORK, ignore_errors=True)
    os.makedirs(WORK, exist_ok=True)
    docx = os.path.join(WORK, "face-em.docx")
    build(faces, docx)
    pdf = render(docx, WORK)
    got = measure(pdf, faces)
    bad = 0
    print("face                        em      line at 20 pt")
    for f in faces:
        v = got[f]
        if v is None:
            print("%-24s  ----    NOT MEASURED" % f)
            bad += 1
        else:
            print("%-24s  %.4f  %.2f pt" % (f, v, v * SIZE_PT))
    if jpath:
        with open(jpath, "w", encoding="utf-8") as fh:
            json.dump(got, fh, indent=1, sort_keys=True)
        print("wrote", jpath)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
