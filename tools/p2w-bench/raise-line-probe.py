"""Probe what a line's w:line and spacing do to a document: raise-line-probe.py <src> <dst> <outdir>."""
import sys, os, re, zipfile, shutil
SRC, DST, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
docs = ["300_prescription_rx","330_cad_drawing_sheet","eq-matrix-05","itr-computation-with-slab-table",
        "price-list-right-aligned-amounts","script-devanagari-heavy-08","313_power_of_attorney",
        "342_packing_list","21_form_labels_x60_values_x300_txtpos","admit-card"]
EM = 1.15
def fix_para(p):
    m = re.search(r'<w:spacing[^/]*/>', p)
    if not m: return p, 0
    s = m.group(0)
    if 'w:lineRule="exact"' not in s: return p, 0
    lm = re.search(r'w:line="(\d+)"', s); bm = re.search(r'w:before="(\d+)"', s)
    if not lm: return p, 0
    line = int(lm.group(1)); before = int(bm.group(1)) if bm else 0
    szm = re.search(r'<w:sz w:val="(\d+)"', p)
    sz = int(szm.group(1))/2.0 if szm else 10.0
    nat = int(round(EM * max(1.0, sz) * 20))
    if line >= nat: return p, 0
    nb = before + line - nat
    if nb < 0: nb = 0
    ns = s.replace('w:before="%d"' % before, 'w:before="%d"' % nb) if bm else s
    ns = re.sub(r'w:line="%d"' % line, 'w:line="%d"' % nat, ns)
    return p.replace(s, ns, 1), 1
n = 0
for d in docs:
    src = os.path.join(SRC, d + ".docx"); dst = os.path.join(OUT, d + ".docx")
    zi = zipfile.ZipFile(src); zo = zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED)
    for i in zi.infolist():
        data = zi.read(i.filename)
        if i.filename == "word/document.xml":
            x = data.decode("utf8")
            def sub(mm):
                global n
                out, k = fix_para(mm.group(0)); n += k; return out
            x = re.sub(r'<w:p\b.*?</w:p>|<w:p/>', sub, x, flags=re.S)
            data = x.encode("utf8")
        zo.writestr(i, data)
    zo.close()
print("paragraphs raised:", n)
