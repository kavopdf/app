"""Compare the pitch a row declares in the .docx against the source PDF's own text, for one document or the corpus."""
import sys, os, re, zipfile, statistics, json, unicodedata
import pymupdf as fitz
CORPUS="/scratch/work/p2w/corpus"; OUT="/scratch/work/p2w/out"
def norm(s):
    s=unicodedata.normalize("NFKC",s)
    return re.sub(r'\s+','',s)
PARA=re.compile(r'<w:p>(.*?)</w:p>', re.S)
def docx_paras(path):
    z=zipfile.ZipFile(path); xml=z.read("word/document.xml").decode("utf8")
    out=[]
    for m in PARA.finditer(xml):
        b=m.group(1)
        t="".join(re.findall(r'<w:t[^>]*>(.*?)</w:t>', b, re.S))
        t=re.sub(r'<[^>]+>','',t)
        t=re.sub(r'&amp;','&',t); t=re.sub(r'&lt;','<',t); t=re.sub(r'&gt;','>',t)
        sp=re.search(r'<w:spacing[^>]*w:before="(\d+)"[^>]*w:line="(\d+)"[^>]*w:lineRule="(\w+)"', b)
        sz=re.search(r'<w:sz w:val="(\d+)"/>', b)
        out.append({"t":norm(t),"before":int(sp.group(1)) if sp else None,
                    "line":int(sp.group(2)) if sp else None,
                    "rule":sp.group(3) if sp else None,
                    "size":(int(sz.group(1))/2.0) if sz else None})
    return out
def src_lines(path):
    d=fitz.open(path); res=[]
    for pno,page in enumerate(d):
        for b in page.get_text("dict")["blocks"]:
            for l in b.get("lines",[]):
                if l.get("dir")!=(1.0,0.0): continue
                t=norm("".join(s["text"] for s in l["spans"]))
                if not t: continue
                res.append({"p":pno,"y":l["bbox"][1],"t":t,"size":l["spans"][0]["size"]})
    return res
def analyse(name):
    pdf=os.path.join(CORPUS,name+".pdf"); docx=os.path.join(OUT,name+".docx")
    if not(os.path.exists(pdf) and os.path.exists(docx)): return None
    src=src_lines(pdf); par=docx_paras(docx)
    # index source lines by text
    by={}
    for s in src: by.setdefault(s["t"],[]).append(s)
    used=set(); seq=[]
    for p in par:
        if not p["t"] or p["before"] is None or p["rule"]!="exact": continue
        cand=by.get(p["t"])
        if not cand: continue
        s=cand.pop(0)
        if id(s) in used: continue
        used.add(id(s))
        seq.append((s["p"], s["y"], (p["before"]+p["line"])/20.0, p["size"] or s["size"]))
    pairs=[]
    for i in range(len(seq)-1):
        a,b=seq[i],seq[i+1]
        if a[0]!=b[0]: continue
        d=b[1]-a[1]
        if not (2<d<60): continue
        pairs.append((d, b[2], b[3]))
    if len(pairs)<8: return {"doc":name,"pairs":len(pairs),"ok":False}
    errs=[p[1]-p[0] for p in pairs]
    ems=[(p[1]-p[0])/max(1.0,p[2]) for p in pairs]
    return {"doc":name,"pairs":len(pairs),"ok":True,
            "src_med":round(statistics.median([p[0] for p in pairs]),2),
            "decl_med":round(statistics.median([p[1] for p in pairs]),2),
            "err_med":round(statistics.median(errs),3),
            "err_mean":round(statistics.fmean(errs),3),
            "em_med":round(statistics.median(ems),4)}
docs=sys.argv[1:]
res=[r for r in (analyse(d) for d in docs) if r]
ok=[r for r in res if r.get("ok")]
for r in sorted(ok,key=lambda x:-x["em_med"]):
    print("%-44s pairs=%3d src=%6.2f decl=%6.2f err=%+7.3f pt  %+7.4f em"%(r["doc"],r["pairs"],r["src_med"],r["decl_med"],r["err_med"],r["em_med"]))
bad=[r for r in res if not r.get("ok")]
print("\ninsufficient matches: %d  (%s)"%(len(bad),", ".join(r["doc"] for r in bad[:8])))
if ok:
    print("MEDIAN over %d documents: err %+.3f pt/line  %+.4f em"%(len(ok),
        statistics.median([r["err_med"] for r in ok]), statistics.median([r["em_med"] for r in ok])))
