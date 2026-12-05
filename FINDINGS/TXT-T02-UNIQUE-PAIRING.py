#!/usr/bin/env python3
"""t02_position_unique - the horizontal-position check, stated so that its pairing is an
identity rather than a guess.

WHY THIS REPLACES THE PAIRING IN verify_txt.py
  The shipped t02 pairs a drawn span's text with a .txt line's text through

      by_text = {key: [columns]}      # kept only when len(set(v)) == 1 and len(key) > 1
      for x, _y, t in runs:
          if by_text.get(key):
              pairs.append((x, by_text[key].pop(0)))     # <-- the k-th occurrence gets
                                                          #     the k-th column, whatever
                                                          #     it is

  `pop(0)` is a FIFO assignment. Where a text occurs once on the page it is an identity and
  the pair is sound. Where it occurs k times - a column of "m", "s", "2", a table of "1"s,
  a repeated header - the pair carries one occurrence's x and another occurrence's column,
  and nothing in the code can tell. That is the fragility. General per-piece pairing made
  eq-mixed-06 fall 88 % -> 32 % on exactly those keys; substring matching made 87 -> 83.
  Both tried to make the ambiguous pairs smarter. This drops them instead.

WHAT IT ASSERTS
  For every text that occurs EXACTLY ONCE among a page's drawn spans and EXACTLY ONCE among
  the page's .txt pieces, the .txt piece sits at the column the drawn span's x says:

      col == round(x / charW)          within max(2, 8 % of col)

  where charW is the leverage-weighted least-squares slope through the origin fitted from
  those same pairs (the shipped estimator, unchanged). The share of such pairs that hold is
  the score; the bar stays 90 %; and the fraction of the page's drawn spans that a unique
  text covers is reported beside it, because a check that judges 12 of 500 spans must say so.

  Pairs exist but not one of them at a positive column is a FAILURE, not an abstention -
  every line of the .txt is flat against the margin. (Same rule, same reason, as the shipped
  check: turning it into an abstain would make the one fault t02 exists for a silent pass.)
  No pairs at all, or a ruler that collapses outside 2-20 pt, is an abstention.

MEASURED, 244-document corpus, engine at HEAD (row format, b8447c4a):
  real .txt          225 pass / 0 fail / 19 abstain   (shipped t02: 228 / 0 / 16)
  median coverage    75 % of drawn spans; p10 29 %
  flat (indent gone) 223 of 236 destroyed files fail  (shipped: 223)
  rand indents       206 of 236 fail                  (shipped: 215)
  columns permuted   106 of 124 fail                  (shipped: 110)
  every indent +7    207 of 236 fail                  (shipped: 205)
"""
import re
import sys

POS_TOLERANCE = 2
POS_DRIFT = 0.08
POS_MID_MIN, POS_MID_MAX = 2.0, 20.0
ROW_TOL = 3.0


def _rtl():
    try:
        sys.path.insert(0, "/scratch/work/app/tools/p2w-bench")
        import verify_txt as V
        return V._RTL_CHARS
    except Exception:
        return re.compile(r"[\u0590-\u08ff\ufb1d-\ufdff\ufe70-\ufefc]")


RTL = _rtl()


def src_pages(path):
    """[(page_no, [x], [baseline], [text])] - every non-empty span, page by page.

    x is the first INKED glyph's x for an upright LTR span that leads with >= 8 spaces
    (the shipped _src_runs rule: an indent can live inside the run, and the bbox edge is
    then the first space's x, not the first character's). Never for RTL: its string order
    is visual, so its first character is not where a reader starts.
    """
    import fitz
    out = []
    d = fitz.open(path)
    for pg in d:
        xs, ys, texts = [], [], []
        for blk in pg.get_text("rawdict")["blocks"]:
            if blk.get("type") != 0:
                continue
            for ln in blk.get("lines", []):
                ltr = tuple(ln.get("dir", (1, 0))) == (1, 0)
                for sp in ln.get("spans", []):
                    chars = sp.get("chars") or []
                    t = "".join(ch.get("c", "") for ch in chars) or sp.get("text", "")
                    if not t.strip():
                        continue
                    x = sp["bbox"][0]
                    lead = len(t) - len(t.lstrip(" "))
                    if ltr and lead >= 8 and not RTL.search(t):
                        for ch in chars:
                            if ch.get("c", " ").strip():
                                x = ch["bbox"][0]
                                break
                    xs.append(x)
                    ys.append(sp["origin"][1] if sp.get("origin") else sp["bbox"][1])
                    texts.append(t.strip())
        out.append((pg.number, xs, ys, texts))
    d.close()
    return out


def txt_pages(path):
    """[(page_index, [(col, line_text, [piece_cols])])] - the .txt, page by page.

    A PIECE is what a drawn span becomes: a line carrying several cells (two or more
    spaces between them) is split into its cells at their own columns; a line that does
    not is one piece at its own leading column.
    """
    with open(path, encoding="utf-8", errors="replace") as f:
        raw = f.read()
    out = []
    for i, body in enumerate(raw.split("\f")):
        lines = []
        for ln in body.splitlines():
            if not ln.strip():
                continue
            col = len(ln) - len(ln.lstrip(" "))
            pcs = []
            if "  " in ln:
                pos = 0
                for seg in re.split(r"(?: {2,})", ln):
                    if seg.strip():
                        at = ln.index(seg, pos)
                        pcs.append(at)
                        pos = at + len(seg)
            else:
                pcs = [col]
            lines.append((col, ln.strip(), pcs))
        out.append((i, lines))
    return out


def _pieces_of(col, text, pcs):
    """[(column, piece_text)] for one line, left to right."""
    if len(pcs) <= 1:
        return [(col, text)]
    ln = " " * col + text
    return [(pcs[k], ln[pcs[k]:(pcs[k + 1] if k + 1 < len(pcs) else len(ln))].strip())
            for k in range(len(pcs))]


def near(c, xd):
    return abs(c - xd) <= max(POS_TOLERANCE, POS_DRIFT * max(1, xd))


def unique_pairs(pages, tpages):
    """[(x, col)] - one per text that is unique on its page on BOTH sides."""
    pairs = []
    for (pno, xs, _ys, texts), (_i, lines) in zip(pages, tpages):
        sx = {}
        for x, t in zip(xs, texts):
            sx.setdefault(t, []).append(x)
        tc = {}
        for c, _t, pcs in lines:
            for pc, ptxt in _pieces_of(c, _t, pcs):
                tc.setdefault(ptxt, []).append(pc)
        for t, xl in sx.items():
            if len(xl) != 1 or len(t) < 2:
                continue
            cl = tc.get(t) or []
            if len(cl) == 1:
                pairs.append((xl[0], cl[0]))
    return pairs


def t02_position_unique(pdf, txt):
    """The check. Returns a dict; "verdict" is pass / fail / abstain.

    pairs   how many identity-grade pairs the page set offered
    share   % of them whose column is where the drawn x says
    coverage%  of the document's drawn spans that a unique text covers - reported, not gated
    mid     the fitted characters-per-point ruler
    """
    pages = src_pages(pdf)
    tpages = txt_pages(txt)
    n_src = sum(len(x) for _p, x, _y, _t in pages)
    pairs = unique_pairs(pages, tpages)
    pos = [(x, c) for x, c in pairs if c > 0]
    cov = round(100.0 * len(pairs) / n_src, 1) if n_src else 0.0
    out = {"pairs": len(pairs), "share": 100, "mid": None,
           "coverage_pct": cov, "verdict": "abstain", "reason": ""}

    if not pairs:
        out["reason"] = "no text is unique on its page on both sides - nothing to judge"
        return out
    if not pos:
        # NOT ONE PAIR AT A POSITIVE COLUMN IS A VERDICT, NOT A SILENCE.
        out.update(share=0, verdict="fail",
                   reason="every judged line is flat against the margin")
        return out

    den = sum(c * c for _x, c in pos)
    num = sum(x * c for x, c in pos)
    mid = (num / den) if den > 0 else None
    if not mid or not (POS_MID_MIN <= mid <= POS_MID_MAX):
        out["reason"] = "the ruler collapsed (mid %s outside 2-20 pt)" % (
            None if mid is None else round(mid, 2))
        return out

    good = sum(1 for x, c in pairs if near(c, round(x / mid)))
    share = round(100.0 * good / len(pairs))
    out.update(share=share, mid=round(mid, 3))
    if len(pairs) < 3:
        out["reason"] = "fewer than 3 pairs - too little to judge"
        return out
    out["verdict"] = "pass" if share >= 90 else "fail"
    if out["verdict"] == "fail":
        out["reason"] = "%d of %d identity-grade pairs sit off their drawn x" % (
            len(pairs) - good, len(pairs))
    return out


if __name__ == "__main__":
    import json
    print(json.dumps(t02_position_unique(sys.argv[1], sys.argv[2]), indent=1))
