#!/usr/bin/env python3
"""Per-item attempt counts, and the skip rule. Three attempts, then skip - never loop.

A run that keeps retrying one hard row looks busy and moves nothing. The goal is the corpus,
not any single row. So an item that is not fixed after three genuine attempts is SKIPPED, and
the run moves on. A skipped item is not deleted: it stays in the list and is revisited in the
last stage of the last cycle.

WHAT COUNTS AS AN ATTEMPT: a real change, built and measured, that did not close the row. Not a
read, not a grep, not "I thought about it". If nothing was changed, it is not an attempt.

State lives in tools/p2w-bench/ATTEMPTS.json and is committed, because the cron's sandbox is new
every run.
"""
import json, os, sys, datetime

MAX_ATTEMPTS = 3
PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ATTEMPTS.json')


def load():
    if not os.path.exists(PATH):
        return {}
    try:
        with open(PATH, encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return {}


def save(d):
    with open(PATH, 'w', encoding='utf-8') as f:
        json.dump(d, f, indent=1, sort_keys=True)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')


def cmd_status(d):
    if not d:
        print("  nothing recorded yet")
        return 0
    skipped = [(k, v) for k, v in d.items() if v.get('state') == 'skipped']
    openr = [(k, v) for k, v in d.items() if v.get('state') != 'skipped']
    print("  %d item(s) tracked: %d open, %d skipped" % (len(d), len(openr), len(skipped)))
    for k, v in sorted(openr):
        print("  OPEN     %-52s attempts %d/%d" % (k[:52], v.get('attempts', 0), MAX_ATTEMPTS))
    for k, v in sorted(skipped):
        print("  SKIPPED  %-52s %s" % (k[:52], (v.get('why') or '')[:70]))
    return 0


def cmd_attempt(d, key):
    e = d.setdefault(key, {'attempts': 0, 'state': 'open'})
    if e.get('state') == 'skipped':
        print("  %s is SKIPPED. Reset it first with --reset if you mean to try again." % key)
        return 1
    e['attempts'] = e.get('attempts', 0) + 1
    e['last_attempt'] = now()
    if e['attempts'] >= MAX_ATTEMPTS:
        e['state'] = 'skipped'
        e.setdefault('why', 'reached %d attempts without closing' % MAX_ATTEMPTS)
        print("  %s: attempt %d/%d - NOW SKIPPED. Move to the next row." % (key, e['attempts'], MAX_ATTEMPTS))
    else:
        print("  %s: attempt %d/%d" % (key, e['attempts'], MAX_ATTEMPTS))
    save(d)
    return 0


def cmd_skip(d, key, why):
    e = d.setdefault(key, {'attempts': 0})
    e['state'] = 'skipped'
    e['why'] = why
    e['skipped_at'] = now()
    save(d)
    print("  %s SKIPPED: %s" % (key, why))
    return 0


def cmd_reset(d, key):
    e = d.setdefault(key, {})
    e['attempts'] = 0
    e['state'] = 'open'
    e.pop('why', None)
    e['reset_at'] = now()
    save(d)
    print("  %s reset - attempts 0/%d" % (key, MAX_ATTEMPTS))
    return 0


def main(argv):
    d = load()
    if len(argv) < 2:
        print("usage: skip.py --status | --attempt <id> | --skip <id> \"why\" | --reset <id>")
        return 2
    c = argv[1]
    if c == '--status':
        return cmd_status(d)
    if c == '--attempt' and len(argv) >= 3:
        return cmd_attempt(d, argv[2])
    if c == '--skip' and len(argv) >= 4:
        return cmd_skip(d, argv[2], argv[3])
    if c == '--reset' and len(argv) >= 3:
        return cmd_reset(d, argv[2])
    print("usage: skip.py --status | --attempt <id> | --skip <id> \"why\" | --reset <id>")
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv))
