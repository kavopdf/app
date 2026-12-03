#!/usr/bin/env python3
"""
DejaVu face audit for a PDF corpus.

Answers, for a directory of PDFs:
  (1) how many are readable, how many carry any DejaVu font
  (2) exact distinct BaseFont strings for DejaVu faces + document count each
  (3) how many documents use a Condensed variant
  (4) same breakdown for non-DejaVu faces Google Docs does not carry
  (5) for the top-3 DejaVu BaseFont strings, what the .docx declares in w:ascii

Read-only: opens PDFs, never writes into the corpus.

Usage:
    python3 dejavu_audit.py --corpus /scratch/work/p2w/corpus \
                            --out    /scratch/work/p2w/out \
                            --json   /scratch/work/audit.json \
                            --md     /scratch/work/audit.md
"""
import argparse
import collections
import json
import os
import re
import sys
import zipfile
from xml.etree import ElementTree as ET

try:
    import pymupdf
except ImportError:  # pragma: no cover
    import fitz as pymupdf

# PDF subset prefixes look like "ABCDEF+" (exactly 6 uppercase letters + '+').
SUBSET_RE = re.compile(r"^[A-Z]{6}\+")

# A BaseFont that is a real DejaVu family, after prefix stripping.
DEJAVU_RE = re.compile(r"^dejavu", re.IGNORECASE)
CONDENSED_RE = re.compile(r"condensed", re.IGNORECASE)

# Font families Google Docs / Google Fonts carry. Anything outside this set and
# outside the generic PostScript bases is flagged as a candidate "missing" face.
# Deliberately generous: this is a triage list, not a verdict.
GOOGLE_CARRIED = {
    "arial", "arialmt", "arialbold", "arialnarrow", "helvetica", "timesnewroman",
    "times", "timesnewromanpsmt", "couriernew", "courier", "georgia", "verdana",
    "tahoma", "trebuchetms", "comicsansms", "impact", "palatino", "palatinolinotype",
    "garamond", "ebgaramond", "bookantiqua", "cambria", "cambriabold", "calibri",
    "consolas", "cambriamath", "symbol", "zapfdingbats", "opensans", "roboto",
    "lato", "montserrat", "oswald", "raleway", "merriweather", "ptsans", "ptserif",
    "notosans", "notoserif", "inter", "poppins", "nunito", "sourcesanspro",
    "sourceserifpro", "firasans", "firago", "librebaskerville", "crimsontext",
    "dancing", "lobster", "arialblack", "couriernewpsmt", "timesnewromanps-boldmt",
}
GENERIC_RE = re.compile(
    r"^(helvetica|times|courier|symbol|zapfdingbats)[-_]?(bold|italic|oblique|"
    r"bolditalic|boldoblique|roman|regular|medium|black|light)?$", re.IGNORECASE)


def strip_subset(name: str) -> str:
    return SUBSET_RE.sub("", name or "")


def normalize(name: str) -> str:
    """Loose key for family grouping: drop subset prefix, punctuation, case."""
    n = strip_subset(name)
    return re.sub(r"[^a-z0-9]", "", n.lower())


def scan_pdf(path):
    """Return (ok, error, [(raw_basefont, normalized), ...] deduped per doc)."""
    seen_raw = {}
    try:
        doc = pymupdf.open(path)
    except Exception as e:  # unreadable / encrypted / truncated
        return False, f"{type(e).__name__}: {e}", []
    try:
        if doc.needs_pass:
            return False, "encrypted (password required)", []
        for page in doc:
            try:
                fonts = page.get_fonts(full=True)
            except Exception:
                continue
            for f in fonts:
                # full=True tuple: (xref, ext, type, basefont, name, encoding, referencer)
                basefont = f[3] if len(f) > 3 else ""
                if not basefont:
                    continue
                seen_raw.setdefault(basefont, normalize(basefont))
    finally:
        doc.close()
    return True, None, sorted(seen_raw.items())


def docx_ascii_faces(path):
    """Set of w:ascii family declarations in word/document.xml."""
    try:
        with zipfile.ZipFile(path) as z:
            xml = z.read("word/document.xml")
    except Exception:
        return None
    try:
        root = ET.fromstring(xml)
    except ET.ParseError:
        return None
    faces = collections.Counter()
    for el in root.iter():
        if el.tag.endswith("}rFonts"):
            for k, v in el.attrib.items():
                if k.endswith("}ascii") and v:
                    faces[v] += 1
    return faces


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", required=True)
    ap.add_argument("--out", default=None)
    ap.add_argument("--json", default=None)
    ap.add_argument("--md", default=None)
    args = ap.parse_args()

    if not os.path.isdir(args.corpus):
        sys.exit(f"corpus directory not found: {args.corpus}")

    pdfs = sorted(
        os.path.join(args.corpus, f)
        for f in os.listdir(args.corpus) if f.lower().endswith(".pdf")
    )

    readable = 0
    errors = {}
    docs_by_raw = collections.defaultdict(set)       # raw BaseFont -> doc stems
    docs_by_norm = collections.defaultdict(set)      # normalized key -> doc stems
    display = {}                                     # normalized key -> example raw
    raw_norm = {}                                    # raw BaseFont -> normalized key
    doc_dejavu = set()
    doc_condensed = set()
    doc_nondejavu_missing = set()
    per_doc_faces = {}

    for p in pdfs:
        stem = os.path.splitext(os.path.basename(p))[0]
        ok, err, faces = scan_pdf(p)
        if not ok:
            errors[stem] = err
            continue
        readable += 1
        per_doc_faces[stem] = faces
        for raw, norm in faces:
            docs_by_raw[raw].add(stem)
            docs_by_norm[norm].add(stem)
            raw_norm[raw] = norm
            display.setdefault(norm, raw)
            if DEJAVU_RE.match(strip_subset(raw)):
                doc_dejavu.add(stem)
                if CONDENSED_RE.search(raw):
                    doc_condensed.add(stem)
            else:
                base = normalize(strip_subset(raw))
                if not GENERIC_RE.match(strip_subset(raw)) and base not in GOOGLE_CARRIED:
                    doc_nondejavu_missing.add(stem)

    # ---- (5) docx declarations for top-3 DejaVu BaseFont strings ----
    top3 = sorted(
        ((n, len(d)) for n, d in docs_by_norm.items()
         if DEJAVU_RE.match(strip_subset(display[n]))),
        key=lambda t: (-t[1], display[t[0]]),
    )[:3]

    docx_map = {}
    if args.out and os.path.isdir(args.out):
        for f in sorted(os.listdir(args.out)):
            if f.lower().endswith(".docx"):
                docx_map[os.path.splitext(f)[0]] = os.path.join(args.out, f)

    top3_detail = []
    for norm, ndocs in top3:
        rows = []
        for stem in sorted(docs_by_norm[norm]):
            dp = docx_map.get(stem)
            if not dp:
                rows.append({"doc": stem, "declared": None, "reason": "no matching .docx"})
                continue
            faces = docx_ascii_faces(dp)
            if faces is None:
                rows.append({"doc": stem, "declared": None, "reason": "docx unreadable"})
            else:
                rows.append({"doc": stem, "declared": dict(faces.most_common())})
        top3_detail.append({
            "basefont": display[norm],
            "raw_strings": sorted(r for r, n in raw_norm.items() if n == norm),
            "n_docs": ndocs,
            "docx": rows,
        })

    # ---- assemble ----
    def table(keys, docs, kind):
        out = []
        for k in sorted(keys, key=lambda k: (-len(docs[k]), display.get(k, k))):
            raw = sorted(r for r, n in raw_norm.items() if n == k)
            out.append({
                "normalized": k,
                "raw_strings": raw,
                "n_docs": len(docs[k]),
                "condensed": bool(CONDENSED_RE.search(" ".join(raw))),
                "kind": kind,
            })
        return out

    dej_keys = [k for k in docs_by_norm if DEJAVU_RE.match(strip_subset(display[k]))]
    other_keys = sorted({
        n for r, n in raw_norm.items()
        if not DEJAVU_RE.match(strip_subset(r))
        and not GENERIC_RE.match(strip_subset(r))
        and n not in GOOGLE_CARRIED
    })

    result = {
        "corpus_dir": args.corpus,
        "n_pdf_files": len(pdfs),
        "n_readable": readable,
        "n_unreadable": len(errors),
        "unreadable": errors,
        "n_docs_any_dejavu": len(doc_dejavu),
        "n_docs_condensed_dejavu": len(doc_condensed),
        "condensed_docs": sorted(doc_condensed),
        "n_docs_nondejavu_missing_candidate": len(doc_nondejavu_missing),
        "dejavu_faces": table(dej_keys, docs_by_norm, "dejavu"),
        "other_missing_candidate_faces": table(other_keys, docs_by_norm, "non-dejavu"),
        "top3_dejavu_docx": top3_detail,
    }

    if args.json:
        with open(args.json, "w") as fh:
            json.dump(result, fh, indent=2, default=list)
    if args.md:
        with open(args.md, "w") as fh:
            fh.write(render_md(result))
    if not args.json and not args.md:
        json.dump(result, sys.stdout, indent=2, default=list)


def render_md(r):
    L = []
    L.append("# DejaVu face audit\n")
    L.append(f"Corpus: `{r['corpus_dir']}`\n")
    L.append("## Readability\n")
    L.append("| metric | n |\n|---|---|")
    L.append(f"| PDF files found | {r['n_pdf_files']} |")
    L.append(f"| readable | {r['n_readable']} |")
    L.append(f"| unreadable | {r['n_unreadable']} |")
    L.append(f"| docs with any DejaVu face | {r['n_docs_any_dejavu']} |")
    L.append(f"| docs with a Condensed DejaVu face | {r['n_docs_condensed_dejavu']} |\n")
    L.append("## DejaVu faces\n")
    L.append("| BaseFont (raw) | docs | condensed |\n|---|---|---|")
    for f in r["dejavu_faces"]:
        L.append(f"| {' / '.join(f['raw_strings'])} | {f['n_docs']} | "
                 f"{'YES' if f['condensed'] else 'no'} |")
    L.append("\n## Non-DejaVu faces Google Docs may lack (candidates)\n")
    if r["other_missing_candidate_faces"]:
        L.append("| BaseFont (raw) | docs |\n|---|---|")
        for f in r["other_missing_candidate_faces"]:
            L.append(f"| {' / '.join(f['raw_strings'])} | {f['n_docs']} |")
    else:
        L.append("_none_\n")
    L.append("\n## Top-3 DejaVu faces: .docx w:ascii declaration\n")
    for t in r["top3_dejavu_docx"]:
        L.append(f"### {t['basefont']} ({t['n_docs']} docs)\n")
        L.append("| doc | w:ascii declared |\n|---|---|")
        for row in t["docx"]:
            if row["declared"] is None:
                L.append(f"| {row['doc']} | not measured — {row.get('reason')} |")
            else:
                L.append(f"| {row['doc']} | "
                         f"{', '.join(f'{k} ({v})' for k, v in row['declared'].items())} |")
        L.append("")
    if r["unreadable"]:
        L.append("## Unreadable\n")
        L.append("| doc | reason |\n|---|---|")
        for k, v in r["unreadable"].items():
            L.append(f"| {k} | {v} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
