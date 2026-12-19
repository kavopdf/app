#!/usr/bin/env python3
"""Prototype: make every page segment fit the sheet Google lays, by shaving table row
declarations into their own slack. General - no document names."""
import sys, zipfile, re, shutil, os, math

FOOT_TW = 440 + int(__import__("os").environ.get("EXTRA","0"))
LF = 1.2               # single line spacing factor for lineRule="auto"
PASSES = 4

def top_elems(xml):
    out=[];depth=0;tbl=0;start=-1;i=0;n=len(xml)
    while i<n:
        if xml.startswith("<w:tbl>",i) or xml.startswith("<w:tbl ",i):
            if tbl==0 and depth==0: start=i
            tbl+=1; i+=6
        elif xml.startswith("</w:tbl>",i):
            if tbl>0: tbl-=1
            if tbl==0 and depth==0 and start>=0: out.append([start,i+8,1]); start=-1
            i+=8
        elif xml.startswith("<w:p>",i) or xml.startswith("<w:p ",i):
            if depth==0 and tbl==0: start=i
            depth+=1; i+=5
        elif xml.startswith("</w:p>",i):
            if depth>0: depth-=1
            if depth==0 and tbl==0 and start>=0: out.append([start,i+6,0]); start=-1
            i+=6
        else: i+=1
    return out

def _attr(tag,key):
    m=re.search(key+r'="(-?\d+)"',tag)
    return int(m.group(1)) if m else None

def para_tw(par):
    m=re.search(r'<w:spacing [^/]*/>',par)
    if not m: return 280
    t=m.group(0)
    before=_attr(t,'w:before') or 0
    line=_attr(t,'w:line')
    rule=re.search(r'w:lineRule="(\w+)"',t)
    rule=rule.group(1) if rule else 'auto'
    sz=re.search(r'<w:sz w:val="(\d+)"',par)
    szpt=(int(sz.group(1))/2.0) if sz else 11.0
    if line is None: lh=szpt*LF*20
    elif rule in ('exact','atLeast'): lh=line
    else: lh=(line/240.0)*szpt*LF*20
    return int(round(before+lh))

def laidTw(d): return (int(round(d/15.0))+1)*15
def decl_for_laid(L): return max(15, L-15)

def rows_of(tbl):
    out=[];i=0
    while True:
        s=tbl.find('<w:tr>',i)
        if s<0: s=tbl.find('<w:tr ',i)
        if s<0: break
        e=tbl.find('</w:tr>',s)
        if e<0: break
        out.append((s,e+7)); i=e+7
    return out

def row_decl(row):
    m=re.search(r'<w:trHeight [^/]*w:val="(\d+)"',row)
    return int(m.group(1)) if m else None

def cell_content_tw(row):
    """the tallest cell's own laid content, in twips"""
    best=0;c=0
    while True:
        ts=row.find('<w:tc>',c)
        if ts<0: ts=row.find('<w:tc ',c)
        if ts<0: break
        te=row.find('</w:tc>',ts)
        if te<0: break
        cell=row[ts:te]
        h=0
        for m in re.finditer(r'<w:p\b.*?</w:p>',cell,re.S):
            h+=para_tw(m.group(0))
        best=max(best,h)
        c=te+7
    return best

def table_tw(tbl):
    return sum(laidTw(row_decl(tbl[s:e])) for s,e in rows_of(tbl) if row_decl(tbl[s:e]) is not None)

def seg_tw(seg):
    h=0
    for s,e,k in top_elems(seg):
        el=seg[s:e]
        if k==1: h+=table_tw(el)
        elif '<w:br w:type="page"/>' in el: h+=280
        else: h+=para_tw(el)
    return h

def shave_table(tbl, need):
    """take `need` twips of laid height out of a table, proportional to each row's slack"""
    rs=rows_of(tbl)
    decls=[row_decl(tbl[s:e]) for s,e in rs]
    slack=[]
    for i,(s,e) in enumerate(rs):
        d=decls[i]
        if d is None: slack.append(0); continue
        slack.append(max(0, laidTw(d)-cell_content_tw(tbl[s:e])))
    total=sum(slack)
    if total<=0: return tbl,0
    take=min(need,total)
    # GREEDY: the row with the most slack gives first. A proportional split barely touches a
    # single tall atLeast row (measured: 4630 tw -> 4247 when the excess was 970), which is the
    # row that actually pushes the table onto a second sheet.
    order=sorted(range(len(rs)), key=lambda i: -slack[i])
    alloc={}
    left=take
    for i in order:
        if left<=0: break
        g=min(slack[i], left)
        if g>0: alloc[i]=g; left-=g
    out=[];cur=0;given=0
    for i,(s,e) in enumerate(rs):
        out.append(tbl[cur:s]); row=tbl[s:e]; cur=e
        if alloc.get(i,0)>0:
            d=decls[i]
            delta=alloc[i]
            nd=d-delta
            # never below the cell's own content
            floor=cell_content_tw(row)
            if laidTw(nd) < floor: nd=decl_for_laid(floor)
            if nd<15: nd=15
            if nd<d:
                row=row.replace('<w:trHeight w:val="%d"'%d, '<w:trHeight w:val="%d"'%nd,1)
                given += laidTw(d)-laidTw(nd)
        out.append(row)
    out.append(tbl[cur:])
    return ''.join(out), given

def fit(xml, page_h_tw):
    budget=page_h_tw-FOOT_TW
    els=top_elems(xml)
    if not els: return xml,0
    out=[];cur=0;i=0;shaved=0
    while i<len(els):
        j=i
        while j<len(els):
            el=xml[els[j][0]:els[j][1]]
            j+=1
            if '<w:br w:type="page"/>' in el: break
        seg=xml[els[i][0]:els[j-1][1]]
        out.append(xml[cur:els[i][0]]); cur=els[j-1][1]
        for _ in range(PASSES):
            need=seg_tw(seg)-budget
            if need<=0: break
            # shave the segment's tables, largest first
            tabs=[(s,e) for s,e,k in top_elems(seg) if k==1]
            tabs.sort(key=lambda t: -table_tw(seg[t[0]:t[1]]))
            moved=0
            for s,e in tabs:
                if need<=0: break
                tbl=seg[s:e]
                new,given=shave_table(tbl, need)
                if given>0:
                    seg=seg[:s]+new+seg[e:]
                    # indices shifted; recompute and continue
                    need-=given; moved+=given; shaved+=given
                    tabs=[(a,b) for a,b,k in top_elems(seg) if k==1]
                    tabs.sort(key=lambda t: -table_tw(seg[t[0]:t[1]]))
                    break
            if moved==0: break
        out.append(seg); i=j
    out.append(xml[cur:])
    return ''.join(out), shaved

def main():
    src,dst=sys.argv[1],sys.argv[2]
    zin=zipfile.ZipFile(src)
    xml=zin.read('word/document.xml').decode('utf-8')
    m=re.search(r'<w:pgSz[^/]*w:h="(\d+)"',xml)
    page_h=int(m.group(1)) if m else 16838
    before=[seg_tw(x) for x in [xml]]
    new,shaved=fit(xml,page_h)
    zout=zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED)
    for it in zin.infolist():
        data=zin.read(it.filename)
        if it.filename=='word/document.xml': data=new.encode('utf-8')
        zout.writestr(it,data)
    zout.close()
    # report
    for label,x in (('BEFORE',xml),('AFTER',new)):
        els=top_elems(x); i=0; segs=[]
        while i<len(els):
            j=i
            while j<len(els):
                el=x[els[j][0]:els[j][1]]; j+=1
                if '<w:br w:type="page"/>' in el: break
            segs.append(seg_tw(x[els[i][0]:els[j-1][1]])); i=j
        budget=page_h-FOOT_TW
        pages=sum(max(1,math.ceil(s/budget)) for s in segs)
        print(f"{label}: pages={pages} segs_pt={[round(s/20,1) for s in segs]}")
    print("shaved tw:",shaved)

main()
