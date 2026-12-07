from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
doc = Document()
SIZES=[2,6,11,24]; ASKS=[14.4,28.8,57.6,86.4]
labels=[]
for sz in SIZES:
    for i,ask in enumerate(ASKS):
        lab = "%s%d" % (chr(ord('a')+SIZES.index(sz)), i)
        labels.append((lab,sz,ask))
        p = doc.add_paragraph()
        pf=p.paragraph_format; pf.space_before=Pt(0); pf.space_after=Pt(0)
        r=p.add_run(lab); r.font.size=Pt(sz)
        pPr=p._p.get_or_add_pPr()
        rPr=OxmlElement('w:rPr')
        e=OxmlElement('w:sz'); e.set(qn('w:val'),str(int(sz*2))); rPr.append(e)
        e2=OxmlElement('w:szCs'); e2.set(qn('w:val'),str(int(sz*2))); rPr.append(e2)
        pPr.append(rPr)
        sp=OxmlElement('w:spacing')
        sp.set(qn('w:line'),str(int(round(ask*20)))); sp.set(qn('w:lineRule'),'exact')
        sp.set(qn('w:before'),'0'); sp.set(qn('w:after'),'0')
        pPr.append(sp)
doc.save('/scratch/work/probe/PROBE-SIZExASK.docx')
import json; json.dump(labels,open('/scratch/work/probe/labels.json','w'))
print(len(labels),'paragraphs')
