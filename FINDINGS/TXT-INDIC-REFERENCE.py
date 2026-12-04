#!/usr/bin/env python3
"""
reftext - the reference the .txt should be judged against, read the way PDF 32000 says.

WHY THIS EXISTS
  Every Indic document in this corpus is drawn by a shaper: one glyph carries a whole
  cluster, the glyph's /ToUnicode entry names whatever the generator happened to write,
  and the string a reader should get is in /ActualText on the enclosing /Span. PDF 32000-1
  section 14.9.4 is explicit: when a marked-content sequence carries /ActualText, that
  string IS the text of the sequence, replacing whatever the glyphs decode to.

  Two readers get this wrong in different directions, and both were measured on the seven
  documents in the brief:

    PDFBox (through PdfToWord) applies /ActualText correctly - and is the only reason the
    .txt carries "संयुक्त", "જીએસટી", "ಸೂಚಿಸಲಾಯಿತು" instead of the CMap's "संर्युक्त",
    "જીએસર્સટી", "ಸೂಚಿಸಲಾಯಿತು".

    PyMuPDF (which t14_row_integrity, verify_txt.glyph_truth and the caller's census all
    use as the reference) emits the /ActualText string AND a residue of the /ToUnicode
    entry, so a glyph whose ToUnicode is "\u0930\u094d\u092f" ('र्य') and whose ActualText
    is "\u092f" ('य') arrives as "यय". Measured: 99 of 108 ActualText blocks on
    script-devanagari-heavy-08 disagree with their own ToUnicode, and the reference carries
    26 extra 'य' and 12 extra 'ं' that the page never declares.

  That is the whole of the "rows whose words are ENTIRELY ABSENT" verdict on the five
  doubled-mark scripts. Against this reference the patched .txt has a ZERO character
  deficit on all six script documents, before and after the engine patch.

USAGE
  from reftext import ref
  text = ref("doc.pdf")            # the characters the page declares, in content-stream order

LIMITS (measured, not assumed)
  Reads page /Contents directly with pikepdf; does not follow Form XObjects, annotations,
  or inherited /Resources. It is a REFERENCE for text content, not a replacement for
  glyph_truth's layout-aware rebuild - it gives no coordinates.
"""
import re
import pikepdf

_SHOW = re.compile(
    r"/ActualText<FEFF([0-9A-Fa-f]*)>"      # 1  the declared text
    r"|/(F\d+)\s+[\d.]+\s+Tf"               # 2  the current font
    r"|(<([0-9A-Fa-f]+)>)Tj"                # 4  one code string
    r"|\[((?:<[0-9A-Fa-f]*>|[-\d.]+|\s)+)\]TJ"   # 5  a kerned array
    r"|(BDC)|(EMC)")


def _font_maps(page):
    maps = {}
    try:
        fonts = page.Resources.Font
    except Exception:
        return maps
    for key, f in fonts.items():
        m = {}
        try:
            if "/ToUnicode" in f:
                data = bytes(f.ToUnicode.read_bytes()).decode("latin-1")
                body = data.split("begincmap", 1)[1]
                for code, dest in re.findall(r"<([0-9A-Fa-f]{2})>\s*<([0-9A-Fa-f]+)>", body):
                    try:
                        m[int(code, 16)] = bytes.fromhex(dest).decode("utf-16-be")
                    except Exception:
                        pass
        except Exception:
            pass
        maps[str(key)] = m
    return maps


def ref(path):
    """The characters each page DECLARES, in content-stream order."""
    pdf = pikepdf.open(path)
    out = []
    for page in pdf.pages:
        maps = _font_maps(page)
        try:
            raw = bytes(page.Contents.read_bytes()).decode("latin-1")
        except Exception:
            continue
        stack = []          # one entry per open BDC: its /ActualText, or None
        pending = None      # the /ActualText of the next BDC
        font = None

        def emit(codes):
            # THE ONE RULE: a sequence that names its text contributes that text and
            # nothing else. The glyphs it drew contribute nothing of their own.
            if stack and stack[-1] is not None:
                return stack[-1]
            return "".join(maps.get(font, {}).get(c, "") for c in codes)

        for m in _SHOW.finditer(raw):
            if m.group(1) is not None:
                pending = bytes.fromhex(m.group(1)).decode("utf-16-be")
            elif m.group(2) is not None:
                font = "/" + m.group(2)
            elif m.group(6):
                stack.append(pending)
                pending = None
            elif m.group(7):
                if stack:
                    stack.pop()
            elif m.group(4) is not None:
                codes = [int(m.group(4)[i:i + 2], 16) for i in range(0, len(m.group(4)), 2)]
                out.append(emit(codes))
            elif m.group(5) is not None:
                codes = []
                for h in re.findall(r"<([0-9A-Fa-f]+)>", m.group(5)):
                    codes += [int(h[i:i + 2], 16) for i in range(0, len(h), 2)]
                if codes:
                    out.append(emit(codes))
    return "".join(out)


if __name__ == "__main__":
    import sys
    print(ref(sys.argv[1]))
