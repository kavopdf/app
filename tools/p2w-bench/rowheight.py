#!/usr/bin/env python3
"""rowheight.py - rewrite w:trHeight on one table of a built .docx, for a Google arm.

    python3 tools/p2w-bench/rowheight.py in.docx out.docx t0=270 t1=240 t1=240:exact

WHY THIS EXISTS. A probe arm is the shipped .docx with one attribute changed, and doing that by hand
costs a run: the 04 Dec finding that took 320_balance_sheet_statutory to 47/47 in Google pointed at
/scratch/work/ramp/edit.py, which lived in a sandbox and was gone by the next slot. This is that script,
kept in the tree.

It rewrites only the named table's w:trHeight values inside word/document.xml and re-zips every other
member unchanged, so the arm differs from the control in exactly the declaration the arm names. A table
is addressed by its index in document order (t0 is the first <w:tbl>). The optional :exact suffix also
rewrites w:hRule - measured 04 Dec, Google does not read hRule, so expect it to be inert.
"""
import sys, zipfile, re, shutil

src, dst = sys.argv[1], sys.argv[2]
spec = {}
for a in sys.argv[3:]:
    k, v = a.split('=')
    spec[k] = v.split(':')          # "270" or "270:exact"

zin = zipfile.ZipFile(src)
xml = zin.read('word/document.xml').decode('utf8')

def rewrite_tables(m):
    return m.group(0)

# split into tables, rewrite the Nth
parts = []
pos = 0
out = []
for i, m in enumerate(re.finditer(r'<w:tbl>.*?</w:tbl>', xml, re.S)):
    out.append(xml[pos:m.start()])
    tbl = m.group(0)
    key = 't%d' % i
    if key in spec:
        val = spec[key][0]
        rule = spec[key][1] if len(spec[key]) > 1 else None
        def fix(mm):
            return '<w:trHeight w:val="%s" w:hRule="%s"' % (val, rule or mm.group(2))
        tbl = re.sub(r'<w:trHeight w:val="(\d+)" w:hRule="(\w+)"', fix, tbl)
    out.append(tbl)
    pos = m.end()
out.append(xml[pos:])
new = ''.join(out)

zout = zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED)
for it in zin.infolist():
    data = zin.read(it.filename)
    if it.filename == 'word/document.xml':
        data = new.encode('utf8')
    zout.writestr(it, data)
zout.close()
print('wrote', dst, 'changed', spec)
