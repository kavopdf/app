#!/usr/bin/env python3
"""Fill the p2w prerender cache for documents the scoring budget never reached.

p2w.py prerenders .docx -> PDF into /scratch/work/p2w/pre inside its own 250 s budget, so a
slice spends part of every call re-prerendering instead of measuring. This does exactly the
same conversion (same binary, same --convert-to pdf, same outdir, one profile per process as
p2w does) outside that budget. It writes nothing else and deletes nothing.
"""
import os, subprocess, sys, time, uuid, glob

PRE = '/scratch/work/p2w/pre'
OUT = '/scratch/work/p2w/out'
missing = [l.strip() for l in open('/scratch/work/missing.txt') if l.strip()]
budget = float(sys.argv[1]) if len(sys.argv) > 1 else 260.0
end = time.time() + budget
CHUNK = 12
PROF = '-env:UserInstallation=file:///tmp/p2w-lo/prefill-%d-%s' % (os.getpid(), uuid.uuid4().hex[:8])

def run(chunk):
    prof = PROF
    os.makedirs(prof.split('file://', 1)[1], exist_ok=True)
    cmd = ['/usr/bin/soffice', '--headless', '--norestore', prof,
           '--convert-to', 'pdf', '--outdir', PRE] + chunk
    p = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, start_new_session=True)
    try:
        p.wait(timeout=max(5, end - time.time()))
    except subprocess.TimeoutExpired:
        p.kill()
    return [f for f in chunk
            if os.path.exists(os.path.join(PRE, os.path.splitext(os.path.basename(f))[0] + '.pdf'))]

todo = [f for f in missing
        if not os.path.exists(os.path.join(PRE, os.path.splitext(os.path.basename(f))[0] + '.pdf'))]
print('to convert: %d' % len(todo), flush=True)
done = 0
for i in range(0, len(todo), CHUNK):
    if time.time() >= end - 10:
        print('budget spent at %d/%d' % (done, len(todo)), flush=True)
        break
    chunk = todo[i:i + CHUNK]
    t = time.time()
    got = run(chunk)
    done += len(got)
    print('chunk %d-%d: %d/%d in %.0fs' % (i, i + len(chunk), len(got), len(chunk), time.time() - t), flush=True)
print('TOTAL %d of %d' % (done, len(todo)), flush=True)
