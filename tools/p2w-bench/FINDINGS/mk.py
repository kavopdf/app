from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()
# kill default styles spacing surprises
def para(text, sz_pt, line_tw=None, exact=True):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(0); pf.space_after = Pt(0)
    r = p.add_run(text)
    r.font.size = Pt(sz_pt)
    if line_tw is not None:
        pPr = p._p.get_or_add_pPr()
        sp = OxmlElement('w:spacing')
        sp.set(qn('w:line'), str(line_tw))
        sp.set(qn('w:lineRule'), 'exact' if exact else 'auto')
        sp.set(qn('w:before'), '0'); sp.set(qn('w:after'), '0')
        pPr.append(sp)
    return p

# A: 2pt text, box declared 14.4 pt exact (288 twentieths)
para('A', 2, 288)
# B: 2pt text, box declared 144 pt exact (2880)
para('B', 2, 2880)
# C: 12pt marker, normal spacing
para('C', 12, None)
doc.save('/scratch/work/probe/PROBE-WLINE-EXACT.docx')
print('written')
