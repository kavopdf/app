#!/usr/bin/env python3
"""tablegap-screen.py - decide, without a human, whether `tablegap.py` is SAFE on a document.

THE DISCRIMINATOR IT IMPLEMENTS. `tablegap.py` folds a table's placing gap out of the empty spacer
paragraph and into the `w:before` of the table's row 0. It is a real lever, and it is not a general
one: applied to every document that has a spacer above a table it cost 15 LibreOffice-clean
documents to gain 1 (`FINDINGS/TABLE-START-IS-THE-SPACER-PARAGRAPH-AND-GOOGLE-CHARGES-IT-A-FLOOR-
21DEC-fixer.md` section 10). The transform is worth running only where the UNTRANSFORMED .docx
already displaces the page - because that displacement is the thing it is paying for. Where the tree
already places the document, the transform only adds a row's height to a page that had no room, and
it breaks `18_displacement`.

So the predicate, measured on the .docx the tree produced, rendered by LibreOffice, and read with
the repo's own matcher:

    PREDICATE HOLDS  <=>  |median per-run dy| >= 2.0 pt   (equivalently 59_shape_anchor FAILs)

THE MEASUREMENT IS NOT A NEW INSTRUMENT. It imports `verify_google.py` - the 42-47 check matcher
the pipeline is scored with - and, through `dy.py`'s own spy, the run population that
`18_displacement` is computed over. `med_dy` is read out of `18_displacement`'s detail, which is
the number the check itself judges (see the note at `verify_google.py:6430`). No PDF is parsed here
that the repo does not already parse.

WHAT IT DOES NOT DO. It does not apply the transform and it does not render the result - it prints
the exact `tablegap.py --apply` command it would run. It also cannot reach Google, which is the
renderer that decides: a document this screen passes is a CANDIDATE for a Google run, not a result.

HONESTY RULES BAKED IN
  * a document that cannot be rendered, scored, or has no upright matched run to take a median of
    is reported UNMEASURED and makes the exit code 1. It is never defaulted to "safe" or "unsafe".
  * `med_dy` is only taken when the population is non-empty; verify_google writes 0.0 for an empty
    population, and 0.0 would read as "safe" on a document nobody measured.
  * the LibreOffice render is the only renderer used, and the header line says so.

USAGE
    tablegap-screen.py <name> [<name> ...]
    tablegap-screen.py --all
    tablegap-screen.py --csv tools/p2w-bench/18DEC-18dis-one-check-47.csv

  --cache <json>   append each measured row and replay it next time, so `--all` (244 documents,
                   ~7 min) can be finished across several 300 s calls on this pod. A cached row is
                   replayed only if the .docx and the source PDF have the same size and mtime and
                   the engine in the tree is the one that wrote it; otherwise it is re-measured.
                   Replayed lines say `(cached)` and are not counted as freshly measured.
  --json <path>    write every row (fresh and replayed) as JSON.
  --verbose        add the dy.py population and the 18_displacement verdict to each line.

EXIT 0  every named document was measured
EXIT 1  at least one could not be measured (named, with the reason)
EXIT 2  no documents selected
"""
import argparse
import csv as _csv
import importlib.util
import json
import os
import shutil
import statistics
import subprocess
import sys
import tempfile
import time
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = "/scratch/work/p2w/out"                      # the corpus .docx, written by the engine
CORPUS = "/scratch/work/p2w/corpus"                # the source PDFs
APPLY_OUT = "/scratch/work/p2w/tablegap-out"       # where an applied copy would be written
PREDICATE_PT = 2.0

# The wrapper first, the binary last - the same order and the same reason as gverify.py:803.
SOFFICE = next((p for p in ("/usr/bin/soffice", "/usr/bin/libreoffice",
                            "/usr/lib/libreoffice/program/soffice.bin") if os.path.exists(p)),
               "soffice")


# ---------------------------------------------------------------- the repo's matcher
def load_matcher():
    """(vg, captured, how). dy.py's mechanism if it is importable from this directory, else
    verify_google.py with the same spy installed here.

    dy.py is preferred because it is the repo's own statement of how to intercept the run
    population, and using it means this tool cannot drift from it. Its module-level HERE is an
    absolute path to the clone it was written in, so a clone elsewhere raises and falls back.
    """
    dy_path = os.path.join(HERE, "dy.py")
    if os.path.exists(dy_path):
        try:
            spec = importlib.util.spec_from_file_location("p2w_dy", dy_path)
            dy = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(dy)
            if getattr(dy, "vg", None) is not None and hasattr(dy, "captured"):
                return dy.vg, dy.captured, "dy.py"
        except Exception:
            pass
    # fallback: verify_google.py + the identical six-line spy
    vg_path = os.path.join(HERE, "verify_google.py")
    spec = importlib.util.spec_from_file_location("p2w_vg", vg_path)
    vg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(vg)
    captured = {}
    _orig = vg.extra_checks

    def _spy(src, gd, s_runs, g_runs, pairs, docx_path=None):
        captured["s_runs"] = s_runs
        captured["g_runs"] = g_runs
        captured["pairs"] = list(pairs)
        return _orig(src, gd, s_runs, g_runs, pairs, docx_path)

    vg.extra_checks = _spy
    return vg, captured, "verify_google.py"


# ---------------------------------------------------------------- the transform's plan
def load_tablegap():
    spec = importlib.util.spec_from_file_location("p2w_tg", os.path.join(HERE, "tablegap.py"))
    tg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tg)
    return tg


def spacer_plan(tg, docx):
    """[(gap_tw, n_w_before_in_row0)] for every spacer directly above a table."""
    x = zipfile.ZipFile(docx).read("word/document.xml").decode("utf-8")
    out = []
    for s0, s1, tw, r0, r1 in tg.plan(x):
        out.append((tw, len(__import__("re").findall(r'w:before="(\d+)"', x[r0:r1]))))
    return out


def apply_command(name, plan, outdir=APPLY_OUT):
    """The exact command this screen would run for `name`, or the reason there is none.

    `--delta` is the spacer's own `before + line`, which is also tablegap.py's default. A document
    with SEVERAL distinct gaps cannot be expressed as one `--delta`; there the command is the
    per-spacer default (no `--delta`), which is the same number for each spacer, and it is marked.
    """
    tg_cmd = "python3 %s" % os.path.join("tools", "p2w-bench", "tablegap.py")
    src = os.path.join(OUT, name + ".docx")
    dst = os.path.join(outdir, name + ".docx")
    if not plan:
        return None, "no spacer directly above a table - tablegap.py would change nothing"
    tws = sorted({p[0] for p in plan})
    if len(tws) == 1:
        return ("%s --apply %s %s --delta %d" % (tg_cmd, src, dst, tws[0]),
                "%d spacer(s), gap %d tw = %.2f pt" % (len(plan), tws[0], tws[0] / 20.0))
    return ("%s --apply %s %s" % (tg_cmd, src, dst),
            "%d spacers, %d distinct gaps %s tw - one --delta cannot carry them all, so the "
            "command uses tablegap.py's per-spacer default (each spacer's own before+line)"
            % (len(plan), len(tws), tws))


# ---------------------------------------------------------------- render
def lo_render(docx, want_pdf, timeout=180):
    """LibreOffice, one private profile and one private outdir per call (gverify.py:855)."""
    tmpdir = tempfile.mkdtemp(prefix="tgscreen-")
    profile = tempfile.mkdtemp(prefix="tgscreen-prof-")
    try:
        r = subprocess.run([SOFFICE, "--headless", "--norestore",
                            "-env:UserInstallation=file://" + profile,
                            "--convert-to", "pdf", "--outdir", tmpdir, docx],
                           capture_output=True, text=True, timeout=timeout)
        pdf = os.path.join(tmpdir, os.path.splitext(os.path.basename(docx))[0] + ".pdf")
        if not os.path.exists(pdf):
            why = (r.stderr or r.stdout or "").strip().splitlines()
            return None, "soffice produced no PDF (exit %s: %s)" % (
                r.returncode, why[-1][:160] if why else "no output")
        os.makedirs(os.path.dirname(want_pdf) or ".", exist_ok=True)
        shutil.move(pdf, want_pdf)
        return want_pdf, None
    except subprocess.TimeoutExpired:
        return None, "soffice did not finish in %ds" % timeout
    finally:
        for d in (tmpdir, profile):
            shutil.rmtree(d, ignore_errors=True)


# ---------------------------------------------------------------- measure one document
def measure(vg, captured, name, keep_render=None):
    """{'ok':True, 'med_dy':float, ...} or {'ok':False, 'why':str}. Never guesses."""
    docx = os.path.join(OUT, name + ".docx")
    src = os.path.join(CORPUS, name + ".pdf")
    if not os.path.exists(docx):
        return {"ok": False, "why": "no %s - the engine has not built this document" % docx}
    if not os.path.exists(src):
        return {"ok": False, "why": "no %s - the source PDF is not in the corpus" % src}

    render = keep_render or os.path.join(tempfile.mkdtemp(prefix="tgscreen-pdf-"), name + ".pdf")
    pdf, why = lo_render(docx, render)
    if pdf is None:
        return {"ok": False, "why": why}

    captured.clear()
    try:
        res = vg.compare(src, pdf, docx)          # --docx: the stored denominators
    except Exception as e:
        return {"ok": False, "why": "verify_google could not score it: %s" % e}
    finally:
        if not keep_render:
            shutil.rmtree(os.path.dirname(pdf), ignore_errors=True)

    # the population 18_displacement judges: matched pairs whose SOURCE run is upright
    s_runs = captured.get("s_runs") or []
    pairs = captured.get("pairs") or []
    upright = {(r["page"], r["ry"], r["text"]) for r in s_runs
               if abs(__import__("math").sin(__import__("math").radians(r["angle"]))) <= 0.02}
    ds = [g["roy"] - r["roy"] for r, g in pairs
          if (r["page"], r["ry"], r["text"]) in upright]

    detail = (res.get("checks", {}).get("18_displacement") or {}).get("detail") or {}
    if not ds:
        # verify_google writes med_dy 0.0 for an empty population. That is not a measurement,
        # and a screen that read it would call an unmeasurable document safe.
        return {"ok": False,
                "why": "no matched upright run to take a median of (upright source runs %d, "
                       "matched pairs %d) - 18_displacement's med_dy would be 0.0 by default"
                       % (len(upright), len(pairs))}

    own_med = statistics.median(ds)
    rep_med = detail.get("med_dy")
    return {
        "ok": True,
        "med_dy": round(own_med, 2),
        "med_dy_reported": rep_med,
        "n_runs": len(ds),
        "worst_dy": round(max(abs(d) for d in ds), 2),
        "n_out": detail.get("n_out"),
        "shape_anchor_ok": (res.get("checks", {}).get("59_shape_anchor") or {}).get("ok"),
        "passed": res.get("passed"), "total": res.get("total"),
        "failed": res.get("failed") or [],
        "agree": (rep_med is None or abs(round(own_med, 1) - rep_med) <= 0.15),
    }


# ---------------------------------------------------------------- cache
def _fingerprint(name):
    fp = {}
    for tag, p in (("docx", os.path.join(OUT, name + ".docx")),
                   ("src", os.path.join(CORPUS, name + ".pdf"))):
        try:
            st = os.stat(p)
            fp[tag] = [st.st_size, int(st.st_mtime)]
        except OSError:
            fp[tag] = None
    return fp


def _cache_load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def _cache_save(path, cache):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(cache, f, indent=1, sort_keys=True)
    os.replace(tmp, path)


# ---------------------------------------------------------------- one line
def fmt_line(name, m, plan, engine):
    head = "%-52s" % name[:52]
    if not m.get("ok"):
        return "%s UNMEASURED  %s" % (head, m.get("why", "unknown"))
    med = m["med_dy"]
    holds = abs(med) >= PREDICATE_PT
    verdict = ("PREDICATE HOLDS  |med_dy|=%.2f >= %.1f pt" % (abs(med), PREDICATE_PT) if holds
               else "PREDICATE FAILS  |med_dy|=%.2f <  %.1f pt" % (abs(med), PREDICATE_PT))
    cmd, note = apply_command(name, plan)
    if cmd is None:
        return "%s med_dy=%+7.2f  %s  CMD: none (%s)" % (head, med, verdict, note)
    if "distinct gaps" in note:
        return "%s med_dy=%+7.2f  %s  CMD: %s   # %s" % (head, med, verdict, cmd, note)
    return "%s med_dy=%+7.2f  %s  CMD: %s" % (head, med, verdict, cmd)


def main(argv):
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("names", nargs="*")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--csv", metavar="FILE")
    ap.add_argument("--cache", metavar="JSON")
    ap.add_argument("--json", metavar="PATH")
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--keep-render", metavar="DIR",
                    help="keep each LibreOffice render here instead of a temp dir")
    a = ap.parse_args(argv[1:])

    names = list(a.names)
    if a.csv:
        with open(a.csv, newline="", encoding="utf-8") as f:
            for row in _csv.DictReader(f):
                n = (row.get("name") or "").strip()
                if n:
                    names.append(n)
    if a.all:
        names += sorted(os.path.splitext(f)[0] for f in os.listdir(OUT) if f.endswith(".docx"))
    seen, order = set(), []
    for n in names:
        if n not in seen:
            seen.add(n)
            order.append(n)
    if not order:
        print("no documents selected - pass names, --all, or --csv FILE", file=sys.stderr)
        return 2

    vg, captured, how = load_matcher()
    tg = load_tablegap()
    engine = None
    try:
        engine = vg._engine_head()
    except Exception:
        pass
    cache = _cache_load(a.cache) if a.cache else {}

    print("# tablegap-screen - LibreOffice leg only. Google is the renderer that decides; a "
          "PREDICATE HOLDS here is a shortlist for a Google run, not a result.")
    print("# predicate: |median per-run dy| >= %.1f pt on the UNTRANSFORMED .docx  "
          "(matcher: %s, engine: %s)" % (PREDICATE_PT, how, engine))

    rows, n_bad, n_cached, n_fresh = [], 0, 0, 0
    for name in order:
        plan = None
        try:
            plan = spacer_plan(tg, os.path.join(OUT, name + ".docx"))
        except Exception:
            plan = None
        row = cache.get(name)
        replayed = False
        if row and row.get("ok") and row.get("engine") == engine \
                and row.get("fp") == _fingerprint(name):
            replayed = True
        if not replayed:
            m = measure(vg, captured, name,
                        keep_render=(os.path.join(a.keep_render, name + ".pdf")
                                     if a.keep_render else None))
            row = dict(m)
            row["engine"] = engine
            row["fp"] = _fingerprint(name)
            row["measured_at"] = time.strftime("%Y-%m-%dT%H:%M:%S")
            n_fresh += 1
            if a.cache:
                cache[name] = row
                _cache_save(a.cache, cache)
        else:
            n_cached += 1
        line = fmt_line(name, row, plan or [], engine)
        print(line + ("   (cached)" if replayed else ""))
        if a.verbose and row.get("ok"):
            print("    dy.py population n=%d worst=%+.2f n_out=%s  18_displacement reported "
                  "med_dy=%s  check %s/%s failed=%s  agree=%s"
                  % (row["n_runs"], row["worst_dy"], row.get("n_out"),
                     row.get("med_dy_reported"), row.get("passed"), row.get("total"),
                     ",".join(row.get("failed") or []) or "-", row.get("agree")))
        if not row.get("ok"):
            n_bad += 1
        rows.append(dict(row, name=name, cmd=apply_command(name, plan or [])[0]))

    measured = [r for r in rows if r.get("ok")]
    holds = [r for r in measured if abs(r["med_dy"]) >= PREDICATE_PT]
    # does the stated equivalence to 59_shape_anchor hold on these renders?
    eq = [r for r in measured if r.get("shape_anchor_ok") is not None]
    eq_bad = [r for r in eq if (abs(r["med_dy"]) >= PREDICATE_PT) == r["shape_anchor_ok"]]
    print("#")
    print("# %d document(s): %d measured, %d UNMEASURED, %d predicate holds (%d fresh, %d cached)"
          % (len(order), len(measured), n_bad, len(holds), n_fresh, n_cached))
    if eq:
        print("# equivalence to 59_shape_anchor: holds on %d of %d measured%s"
              % (len(eq) - len(eq_bad), len(eq),
                 "" if not eq_bad else " - disagrees on " +
                 ", ".join(r["name"] for r in eq_bad)))
    if n_bad:
        print("# UNMEASURED: " + ", ".join(r["name"] for r in rows if not r.get("ok")))

    if a.json:
        os.makedirs(os.path.dirname(a.json) or ".", exist_ok=True)
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump({"engine": engine, "matcher": how, "predicate_pt": PREDICATE_PT,
                       "rows": rows}, f, indent=1)
    return 0 if n_bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
