"""Rewrite w:trHeight on chosen table rows of a .docx: edit-rowheight.py <src> <dst> "idx:height,idx:height"."""
import sys, zipfile, re, shutil, os

src, dst, spec = sys.argv[1], sys.argv[2], sys.argv[3]
# spec: "idx:newheight,idx:newheight"  (row index -> w:trHeight val)
edits = {}
if spec not in ("", "none"):
    for part in spec.split(","):
        i, v = part.split(":")
        edits[int(i)] = v

zin = zipfile.ZipFile(src)
items = [(i, zin.read(i.filename)) for i in zin.infolist()]
zin.close()
out = []
changed = 0
for info, data in items:
    if info.filename == "word/document.xml":
        d = data.decode("utf-8")
        rows = re.findall(r"<w:tr\b.*?</w:tr>", d, re.S)
        for idx, newv in edits.items():
            r = rows[idx]
            new = re.sub(r'(<w:trHeight[^>]*w:val=")(\d+)(")', lambda m: m.group(1) + newv + m.group(3), r, count=1)
            if new == r:
                print("skip row", idx, "(no trHeight)"); continue
            d = d.replace(r, new, 1)
            rows = re.findall(r"<w:tr\b.*?</w:tr>", d, re.S)
            changed += 1
        data = d.encode("utf-8")
    out.append((info, data))
zo = zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED)
for info, data in out:
    zi = zipfile.ZipInfo(info.filename, date_time=info.date_time)
    zi.compress_type = zipfile.ZIP_DEFLATED
    zi.external_attr = info.external_attr
    zo.writestr(zi, data)
zo.close()
print("edits applied:", changed, "->", dst)
