#!/usr/bin/env python3
"""charge-break-runs.py - a page-break run declares the size of the paragraph that carries it.

THE DEFECT, AND WHY IT IS THE SAME ONE AS THE ANCHOR CARRIER

DocxWriter writes each declared page break as its own paragraph:

    <w:p><w:pPr>...<w:spacing w:line="1" w:lineRule="exact"/>...<w:rPr><w:sz w:val="2"/></w:rPr></w:pPr>
         <w:r><w:br w:type="page"/></w:r></w:p>

The paragraph mark declares `sz=2` (1 pt) and the paragraph declares `line=1` exact, so the writer
charges the break about 0.05 pt. The RUN carries no `<w:rPr>` at all, so it inherits `docDefaults` -
Calibri 11 pt - and a renderer that bills the RUN's line box rather than the paragraph mark's lays
the paragraph at ~1.28 x 11 = 13.44 pt. That is the same 13.44 pt per paragraph measured on
`eq-matrix-05`'s anchor carriers (`FINDINGS/18DEC-THE-EQ-MATRIX...`), and the same fix that took
041122 from 12 to 11 Google pages when it was applied to the anchor runs (`7b38fcc0f`, later
reverted for its corpus cost on the anchor runs).

A break draws no glyph. Its run size cannot legitimately be larger than the paragraph mark that
already declares 1 pt, so this is not a re-pitch: it states a size the paragraph already declares.

WHAT IT DOES

For every `<w:p>` that carries no text and no drawing and contains a `<w:br w:type="page"/>` run,
give each such run an `<w:rPr>` of the paragraph mark's own `sz`/`szCs` when the run has none.
Nothing else in the document changes.

SCOPE. Only documents that declare page breaks with their own paragraph - measured 18 of the 244,
47 such paragraphs. Every other document is byte-identical.

    python3 tools/p2w-bench/charge-break-runs.py <docx-dir> [--dry-run] [--only NAME]
"""
import os
import re
import sys
import zipfile

BREAK_RUN = re.compile(r'<w:r>(<w:br w:type="page"/>)(?:</w:r>)')
MARK_SZ = re.compile(r'<w:pPr>(?:(?!</w:pPr>).)*?<w:rPr><w:sz w:val="(\d+)"' , re.S)


def paragraphs(xml):
    """[(start, end)] for every top-level <w:p>, depth counted (text boxes nest their own)."""
    out = []
    i = 0
    n = len(xml)
    while i < n:
        s = xml.find('<w:p>', i)
        s2 = xml.find('<w:p ', i)
        if s < 0 and s2 < 0:
            break
        if s < 0 or (0 <= s2 < s):
            s = s2
        depth = 0
        k = s
        end = -1
        while k < n:
            no = xml.find('<w:p>', k)
            no2 = xml.find('<w:p ', k)
            if no < 0 or (0 <= no2 < no):
                no = no2
            nc = xml.find('</w:p>', k)
            if nc < 0:
                break
            if 0 <= no < nc:
                depth += 1
                k = no + 5
            else:
                depth -= 1
                if depth == 0:
                    end = nc + 6
                    break
                k = nc + 6
        if end < 0:
            break
        out.append((s, end))
        i = end
    return out


def charge(xml):
    """(new xml, number of break runs that declared a size)."""
    done = 0
    out = []
    last = 0
    for (s, e) in paragraphs(xml):
        pp = xml[s:e]
        if '<w:t' in pp or '<w:drawing' in pp or 'w:type="page"' not in pp:
            continue
        m = MARK_SZ.search(pp)
        if not m:
            continue
        sz = m.group(1)
        new = BREAK_RUN.sub(
            '<w:r><w:rPr><w:sz w:val="%s"/><w:szCs w:val="%s"/></w:rPr><w:br w:type="page"/></w:r>'
            % (sz, sz), pp)
        if new != pp:
            done += new.count('<w:rPr><w:sz w:val="%s"/><w:szCs' % sz)
            out.append((s, e, new))
    if not done:
        return xml, 0
    parts = []
    cur = 0
    for (s, e, new) in out:
        parts.append(xml[cur:s])
        parts.append(new)
        cur = e
    parts.append(xml[cur:])
    return "".join(parts), done


def charge_docx(path):
    """Rewrite one .docx in place. Returns the number of runs that declared a size."""
    with zipfile.ZipFile(path) as z:
        items = {i.filename: z.read(i.filename) for i in z.infolist()}
    if "word/document.xml" not in items:
        return 0
    xml = items["word/document.xml"].decode("utf-8")
    new, done = charge(xml)
    if not done:
        return 0
    items["word/document.xml"] = new.encode("utf-8")
    tmp = path + ".tmp"
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in items.items():
            z.writestr(name, data)
    os.replace(tmp, path)
    return done


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    d = argv[1]
    dry = "--dry-run" in argv
    only = None
    if "--only" in argv:
        i = argv.index("--only")
        if i + 1 < len(argv):
            only = argv[i + 1]
    names = sorted(f for f in os.listdir(d) if f.lower().endswith(".docx"))
    if only:
        names = [n for n in names if n[:-5] == only]
    touched = total = 0
    for n in names:
        p = os.path.join(d, n)
        if dry:
            with zipfile.ZipFile(p) as z:
                xml = z.read("word/document.xml").decode("utf-8")
            _, done = charge(xml)
            if done:
                touched += 1
                total += done
                print("  %-40s %d break run(s)" % (n[:-5][:40], done))
            continue
        done = charge_docx(p)
        if done:
            touched += 1
            total += done
            print("  %-40s %d break run(s)" % (n[:-5][:40], done))
    print("charge-break-runs: %d document(s), %d run(s)%s"
          % (touched, total, " (dry run)" if dry else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
