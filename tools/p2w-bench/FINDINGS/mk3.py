from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
ASKS = [14.4, 28.8, 57.6, 86.4, 115.2, 144.0]
labels = "ABCDEF"
for lab, ask in zip(labels, ASKS):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(0); pf.space_after = Pt(0)
    r = p.add_run(lab); r.font.size = Pt(11)
    pPr = p._p.get_or_add_pPr()
    # paragraph-mark run properties -> 2pt, so the mark cannot set an 11pt floor
    rPr = OxmlElement('w:rPr')
    sz = OxmlElement('w:sz'); sz.set(qn("w:val"), "22"); rPr.append(sz)
    szcs = OxmlElement('w:szCs'); szcs.set(qn("w:val"), "22"); rPr.append(szcs)
    pPr.append(rPr)
    sp = OxmlElement('w:spacing')
    sp.set(qn('w:line'), str(int(round(ask*20))))
    sp.set(qn('w:lineRule'), 'exact')
    sp.set(qn('w:before'), '0'); sp.set(qn('w:after'), '0')
    pPr.append(sp)
# trailing 12pt marker
p = doc.add_paragraph(); p.paragraph_format.space_before=Pt(0); p.paragraph_format.space_after=Pt(0)
r = p.add_run('Z'); r.font.size = Pt(12)
doc.save('/scratch/work/probe/PROBE-WLINE-SERIES-11PT.docx')
print('asks', ASKS)
