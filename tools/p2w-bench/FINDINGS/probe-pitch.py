from docx import Document
from docx.shared import Pt, Inches
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

d = Document(); s = d.sections[0]
s.page_width, s.page_height = Inches(8.27), Inches(11.69)
s.top_margin = s.bottom_margin = Inches(0.7); s.left_margin = s.right_margin = Inches(1)

def para(text, line_pt=None, before_pt=0, after_pt=0, size=10):
    p = d.add_paragraph(); pf = p.paragraph_format
    pf.space_before = Pt(before_pt); pf.space_after = Pt(after_pt)
    pPr = p._p.get_or_add_pPr()
    sp = pPr.find(qn('w:spacing'))
    if sp is None:
        sp = OxmlElement('w:spacing'); pPr.append(sp)
    if line_pt is not None:
        sp.set(qn('w:line'), str(int(round(line_pt*20)))); sp.set(qn('w:lineRule'), 'exact')
    r = p.add_run(text); r.font.size = Pt(size); r.font.name = 'Arial'

# A: engine shape - pitch in w:before, hairline exact box
for i in range(10): para('A%d' % i, 0.6, 12.0)
# B: whole pitch in the exact box (agent's patch), declared 12.6
for i in range(10): para('B%d' % i, 12.6, 0.0)
# C: same, corrected for Google's 23/24 charge
for i in range(10): para('C%d' % i, 12.6*24/23.0, 0.0)
d.save('/scratch/output/probe-pitch.docx'); print('ok')
