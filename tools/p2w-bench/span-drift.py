"""Measure real vertical growth: match text spans by their text, not by their index.

Why this exists
---------------
The page-count class is "the body is laid taller in Google than in the source". Two earlier
methods failed to measure it:

  ink tops   - a glyph bbox starts lower than its line box when the ascent is smaller than the
               box, so the offset looks like growth. On 340 the first block read 7.9 pt "low"
               while the engine's own w:before was exactly where Google put it.
  baselines  - index matching, and the render splits and merges spans the source keeps whole
               (50 source spans against 64 render spans on 340), so index N in one is not
               index N in the other. It produced a negative drift on line 3.

So: match by text. For each source span, find the render span with the same text and compare
their origins. Spans that cannot be matched are reported, not silently dropped.

Usage
-----
    python3 span-drift.py <source.pdf> <render.pdf> [--limit N]
"""
import sys
import pymupdf


def spans(path):
    """[(text, origin_y, origin_x, size)] for every non-empty span, in reading order."""
    doc = pymupdf.open(path)
    out = []
    for pno, page in enumerate(doc):
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for sp in line.get("spans", []):
                    t = sp["text"].strip()
                    if not t:
                        continue
                    out.append((t, round(sp["origin"][1], 2), round(sp["origin"][0], 2),
                                round(sp["size"], 2), pno))
    return out


def match(src, ren):
    """Pair each source span with the first unused render span of the same text."""
    pool = {}
    for i, r in enumerate(ren):
        pool.setdefault(r[0], []).append(i)
    used = set()
    pairs, missing = [], []
    for s in src:
        bucket = pool.get(s[0]) or []
        pick = None
        for i in bucket:
            if i not in used:
                pick = i
                break
        if pick is None:
            missing.append(s)
            continue
        used.add(pick)
        pairs.append((s, ren[pick]))
    return pairs, missing, [r for i, r in enumerate(ren) if i not in used]


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    limit = 20
    if "--limit" in argv:
        limit = int(argv[argv.index("--limit") + 1])
    src, ren = spans(argv[1]), spans(argv[2])
    pairs, missing, extra = match(src, ren)

    print("source spans %d | render spans %d | matched %d | unmatched %d | render-only %d"
          % (len(src), len(ren), len(pairs), len(missing), len(extra)))

    drifts = []
    print("\n%-34s %8s %8s %8s" % ("text", "source", "render", "drift"))
    for s, r in pairs[:limit]:
        d = round(r[1] - s[1], 2)
        drifts.append((d, s[0]))
        print("%-34s %8.2f %8.2f %8.2f" % (s[0][:34], s[1], r[1], d))

    if drifts:
        vals = [d for d, _ in drifts]
        n = len(vals)
        mean = sum(vals) / n
        print("\nmatched %d | drift min %.2f | max %.2f | mean %.2f" % (n, min(vals), max(vals), mean))
        neg = [t for d, t in drifts if d < -1]
        if neg:
            print("NEGATIVE drift on %d span(s) - the match is still wrong for: %s"
                  % (len(neg), ", ".join(neg[:4])))
        worst = sorted(drifts, key=lambda x: -abs(x[0]))[:5]
        print("largest drift:")
        for d, t in worst:
            print("   %8.2f  %s" % (d, t[:44]))
    if missing:
        print("\nunmatched source spans (no render span with that exact text):")
        for s in missing[:8]:
            print("   %s" % s[0][:60])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
