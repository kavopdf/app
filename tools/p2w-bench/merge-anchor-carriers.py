#!/usr/bin/env python3
"""merge-anchor-carriers.py - one line box per page instead of one per anchored box.

THE DEFECT

Eight documents are refused in Google before they are scored: gverify writes
`status: page_count_refused` because the render drew a different number of pages than the source PDF.
Five are one page over, two are two pages over, one is one page over. The extra page is blank.

`DocxWriter.anchorShape()` (:5628) writes one `<w:p>` per anchored text box. The box is anchored to the
paper (`wp:positionH/V relativeFrom="page"`, `wp:wrapNone`), so the paragraph buys nothing visually -
but Google Docs bills it the line box of its own `sz=2` run, about 0.83 pt, even though
`w:line="1" w:lineRule="exact"` asks for nothing. The engine's own comment at :905 already says so, and
the same rule is already applied to shapes that come out of a table pass (`Ctx.shapeCarrier`) and to
those `shapeRun()` writes from the body. It was never applied to the ones `anchorShape()` writes.

Measured on `60_page_border`, and it closes to 0.8 pt:

    declared flow off the XML      804.25 pt
    paper                          841.90 pt
    model headroom                 +37.6 pt  (so the budget guard correctly does not shave)
    carrier paragraphs on the page 47
    what Google bills each         ~0.83 pt
    Google's real flow             843.3 pt  -> over by 1.4 pt -> one blank page

WHY A POST-PROCESSOR AND NOT AN ENGINE CHANGE

The finding that proved this measured it as a pure `.docx` edit, so the renderer was the only variable.
Doing it here keeps that property and keeps the engine untouched: nothing about what the engine writes
changes, only that N identical carrier paragraphs on a page become one carrying the same N runs.

WHAT IT DOES

Scans each page's XML for runs of consecutive `<w:p>` elements whose prefix is exactly the
`anchorShape` carrier (`SHAPE_PARA_PPR` with `sz=2`) and whose body is only `<w:r><w:drawing>…</w:drawing></w:r>`
runs, moves every run of the 2nd..Nth into the first, and deletes the emptied paragraphs.

CONSECUTIVE ONLY. Merging across an intervening text paragraph would move an anchor's host and is a
different change; the documents measured here have their carriers consecutive.

DEPTH COUNTED, NOT REGEXED. A box's `w:txbxContent` holds its own `<w:p>` elements, so a non-greedy
regex truncates the paragraph at the first inner `</w:p>` and corrupts the file.

    python3 tools/p2w-bench/merge-anchor-carriers.py <docx-dir> [--dry-run] [--only NAME]
"""
import json
import os
import re
import sys
import zipfile

# Exactly what anchorShape writes before the runs. Kept as one string so a change in DocxWriter shows
# up here as "nothing matched" rather than as a silent half-merge.
PREFIX = ('<w:p><w:pPr><w:snapToGrid w:val="0"/>'
          '<w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="0" w:after="0"'
          ' w:line="1" w:lineRule="exact"/>'
          '<w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr></w:pPr>')

RUN_ONLY = re.compile(r'^(?:<w:r><w:drawing>.*?</w:drawing></w:r>)+$', re.S)


def paragraphs(xml):
    """[(start, body_start, body_end, end)] for every top-level <w:p>, depth counted.

    Depth, because w:txbxContent nests its own paragraphs. A regex would stop at the first inner
    </w:p> and hand back a fragment that ends mid-box.
    """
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
        # find the matching </w:p> by depth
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
        # body = between the prefix and </w:p>
        bs = s + len(PREFIX) if xml.startswith(PREFIX, s) else -1
        out.append((s, bs, end - 6, end))
        i = end
    return out


def merge_page(xml):
    """One merged page XML and how many carriers were folded away."""
    ps = paragraphs(xml)
    carriers = []
    for (s, bs, be, e) in ps:
        if bs < 0:
            continue
        if not RUN_ONLY.match(xml[bs:be]):
            continue
        carriers.append((s, bs, be, e))
    if len(carriers) < 2:
        return xml, 0
    # consecutive only: carrier k's end must be carrier k+1's start
    groups = []
    cur = [carriers[0]]
    for c in carriers[1:]:
        if c[0] == cur[-1][3]:
            cur.append(c)
        else:
            groups.append(cur)
            cur = [c]
    groups.append(cur)
    folded = 0
    # rebuild from the end so earlier offsets stay valid
    for g in reversed(groups):
        if len(g) < 2:
            continue
        first = g[0]
        runs = "".join(xml[c[1]:c[2]] for c in g)
        merged = PREFIX + runs + "</w:p>"
        # everything from first start to last end becomes the merged paragraph
        xml = xml[:first[0]] + merged + xml[g[-1][3]:]
        folded += len(g) - 1
    return xml, folded


def read_docx(raw):
    """{name: bytes} for a .docx held in memory, or None when it is not a readable package.

    corpus-convert.py calls this so the merge happens before the cache key is written - a key taken
    from an unmerged file would let the next slice skip a document that still carries the defect.
    """
    import io
    try:
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            return {i.filename: z.read(i.filename) for i in z.infolist()}
    except Exception:
        return None


def write_docx(path, items):
    """Rewrite a .docx in place from {name: bytes}, atomically.

    Atomic because a killed worker must not leave a half-written package: corpus-convert's _docx_ok
    treats a truncated zip as "not converted", and the document would then be re-converted on every
    slice for ever.
    """
    tmp = path + ".tmp"
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in items.items():
            z.writestr(name, data)
    os.replace(tmp, path)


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
        try:
            with zipfile.ZipFile(p) as z:
                items = {i.filename: z.read(i.filename) for i in z.infolist()}
        except Exception as e:
            print("  %-40s ERR %s" % (n[:-5][:40], e))
            continue
        if "word/document.xml" not in items:
            continue
        xml = items["word/document.xml"].decode("utf-8")
        new, folded = merge_page(xml)
        if not folded:
            continue
        total += folded
        touched += 1
        print("  %-40s %d carrier(s) folded" % (n[:-5][:40], folded))
        if dry:
            continue
        items["word/document.xml"] = new.encode("utf-8")
        tmp = p + ".tmp"
        with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
            for name, data in items.items():
                z.writestr(name, data)
        os.replace(tmp, p)
    print("merge-anchor-carriers: %d document(s), %d carrier(s) folded%s"
          % (touched, total, " (dry run)" if dry else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
