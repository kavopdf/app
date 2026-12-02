import os, sys, shutil, subprocess, hashlib, zipfile, json
from concurrent.futures import ThreadPoolExecutor

ROOT = "/scratch/work/CS"
WORK = os.path.join(ROOT, "tools", "engine-verify")
CP = "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"
PDF_DIR = "/scratch/work/p2w/corpus"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/scratch/work/variant/out"
JAVA = "/scratch/work/.p2w-jdk/jdk/bin/java"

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
        r = subprocess.run([JAVA, "-cp", CP, "ConvertAll", shard, OUT],
                           cwd=WORK, capture_output=True, text=True, timeout=270)
        return (k, r.returncode, (r.stdout or "")[-200:] + (r.stderr or "")[-300:])
    except subprocess.TimeoutExpired:
        return (k, 124, "timeout")

with ThreadPoolExecutor(max_workers=N) as ex:
    for res in ex.map(run_shard, range(N)):
        print("shard", res[0], "rc", res[1], res[2][:120].replace("\n", " "), flush=True)

have = len([f for f in os.listdir(OUT) if f.endswith(".docx")])
print("converted", have, "of", len(pdfs), flush=True)
