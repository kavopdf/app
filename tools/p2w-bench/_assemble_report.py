#!/usr/bin/env python3
"""Assemble /tmp/report.md from report.py's own body plus this run's prose, in one pass.

The generator owns every number; this only inserts prose between the header and `## Progress`.
Kept separate so the beats counter does not move between generation and validation.
"""
import re
import sys

s = open("tools/p2w-bench/REPORT.md").read()
m = re.search(r"```\n(# P2W Fixer.*?)\n```", s, re.S)
if not m:
    sys.exit("REPORT.md has no fenced body - report.py changed shape")
body = m.group(1)
lines = body.split("\n")
title = lines[0]
# THE HEADER LINE IS THE RUN'S DATE, NOT A DATE IN NOVEMBER.
#
# This searched for a line starting "**24 Nov", which was the shape on 24 Nov 2026 and has not been
# the shape since: report.py now writes "**19 Dec 2026 · slot 09:14 -> running IST · 40 min**". The
# assembler therefore raised IndexError on every run after the first, and a run that could not
# assemble wrote its report by hand - which is how a LAST-MESSAGE.md drifts from report.py's own
# numbers. Matched on the bold date line itself: the first "**" line after the title.
hdr = [l for l in lines[:6] if l.startswith("**")][0]
# EVERY GENERATED ROW SURVIVES. This kept only the part from "## Progress" onwards, so the whole
# "## Clean count" table and the self-check rows between the header and it were dropped from the
# report - and `lastmessage.py` refuses a message that is missing a row `report.py` produced (it
# named the .txt "Measured" row). The prose goes in after the header; the generator's own body is
# kept whole from the header line onwards.
after_hdr = body[body.index(hdr) + len(hdr):]
mine = open("/tmp/mine.md").read()
out = title + "\n\n" + hdr + "\n\n" + mine + after_hdr
open("/tmp/report.md", "w").write(out)
print("wrote /tmp/report.md (%d bytes)" % len(out))
