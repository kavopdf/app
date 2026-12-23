"""Convert a set of PDFs through several engine variants in parallel and keep each variant's .docx for comparison."""
import os, sys, shutil, subprocess, hashlib, zipfile, json
from concurrent.futures import ThreadPoolExecutor

ROOT = "/scratch/work/CS"
WORK = os.path.join(ROOT, "tools", "engine-verify")
CP = "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"
PDF_DIR = "/scratch/work/p2w/corpus"
# A FLAG IS NOT AN OUTPUT DIRECTORY, AND THIS TOOL USED TO THINK IT WAS.
#
# `OUT = sys.argv[1]` with no guard means `variant-convert.py --help` - which is how every
# self-check, every shell completion and every person asks a tool what it does - creates a
# directory named `--help` and converts the WHOLE corpus into it. Measured 23 Dec 2026: the
# repository carries `tools/engine-verify/--help/` with 488 tracked files in it (244 .docx and
# 244 .txt), and the .docx in it were rewritten again this run by a `--plan` pass. That is 67 MB
# of engine output committed as if it were source, growing on every run that asks the tool for
# help, and nothing in the pipeline reads it.
#
# So: refuse anything that starts with `-` as an output directory, and answer `--help` with the
# usage line instead of doing work. A tool that does its job when asked what it does is not
# convenient, it is expensive.
if len(sys.argv) > 1 and sys.argv[1].startswith("-"):
    sys.stderr.write("usage: variant-convert.py <output-directory>\n")
    sys.stderr.write("       converts every corpus PDF into <output-directory>; "
                     "it does not answer flags, and a flag is not a directory.\n")
    raise SystemExit(2)
OUT = sys.argv[1] if len(sys.argv) > 1 else "/scratch/work/variant/out"
JAVA = "/scratch/work/.p2w-jdk/jdk/bin/java"
# THE FLAG IS PART OF THE ARM. An arm that cannot carry its own -D flags is not an arm: the
# engine reads every construct off System.getProperty, so the props ARE the change and the
# compiled classes are identical between HEAD and the arm. Added 16 Dec by the fixer run.
PROPS = [t for t in os.environ.get("P2W_PROPS", "").split() if t.startswith("-D")]

os.makedirs(OUT, exist_ok=True)
pdfs = sorted(f for f in os.listdir(PDF_DIR) if f.endswith(".pdf"))
todo = [f for f in pdfs if not os.path.exists(os.path.join(OUT, f[:-4] + ".docx"))]
print("total", len(pdfs), "todo", len(todo), flush=True)

N = 8
shards = [[] for _ in range(N)]
for i, f in enumerate(todo):
    shards[i % N].append(f)

def run_shard(k):
    files = shards[k]
    if not files:
        return (k, 0, "empty")
    shard = "/scratch/work/.vc-shard-%d" % k
    shutil.rmtree(shard, ignore_errors=True)
    os.makedirs(shard, exist_ok=True)
    for f in files:
        os.symlink(os.path.join(PDF_DIR, f), os.path.join(shard, f))
    try:
        r = subprocess.run([JAVA] + PROPS + ["-cp", CP, "ConvertAll", shard, OUT],
                           cwd=WORK, capture_output=True, text=True, timeout=270)
        return (k, r.returncode, (r.stdout or "")[-200:] + (r.stderr or "")[-300:])
    except subprocess.TimeoutExpired:
        return (k, 124, "timeout")

with ThreadPoolExecutor(max_workers=N) as ex:
    for res in ex.map(run_shard, range(N)):
        print("shard", res[0], "rc", res[1], res[2][:120].replace("\n", " "), flush=True)

# THE PRODUCT IS NOT THE BINARY'S RAW OUTPUT. corpus-convert.py folds the anchorShape() carrier
# paragraphs with _merge_carriers() before it keys a file, and this tool did not - so an arm built
# here differs from the corpus the gate scores on 44 of 244 documents, and a page count measured on
# it is not the product's page count. Measured 16 Dec: 041122-Account_Opening_Form is 12 Google
# pages as the pipeline ships it and 14 as raw ConvertAll writes it. Run the same pass.
import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("_cc", os.path.join(ROOT, "tools/p2w-bench/corpus-convert.py"))
_cc = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_cc)
_folded = 0
for _f in sorted(os.listdir(OUT)):
    if _f.endswith(".docx"):
        _folded += _cc._merge_carriers(os.path.join(OUT, _f)) or 0
print("carriers folded:", _folded, flush=True)

have = len([f for f in os.listdir(OUT) if f.endswith(".docx")])
print("converted", have, "of", len(pdfs), flush=True)
