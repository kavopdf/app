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

# NOT EVERY KIND OF WORK DESERVES THE SAME NUMBER OF TRIES.
#
# A regression row is one document failing one check - a narrow, mechanical thing that a second and
# third angle can still crack, so it gets ten. A page-count row is a whole-document reflow and there
# are only two mechanisms behind it (the row-height ladder and the w:before flat), so five is plenty
# and a sixth attempt is the same two mechanisms again. Everything else gets the original three.
#
# Keyed by the item's own `kind` from pending.py. Anything not named here uses MAX_ATTEMPTS.
LIMITS = {
    'regression': 10,
    'page-count': 5,
}

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ATTEMPTS.json')


def limit_for(key):
    """How many attempts this item gets. The kind is the part before the first colon."""
    kind = key.split(':', 1)[0] if ':' in key else key
    return LIMITS.get(kind, MAX_ATTEMPTS)


def item_id(kind, who):
    """A stable id for a pending item. pending.py emits (kind, who) and both are stable across runs."""
    return '%s:%s' % (kind, who)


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
        print("  OPEN     %-52s attempts %d/%d" % (k[:52], v.get('attempts', 0), limit_for(k)))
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
    _lim = limit_for(key)
    if e['attempts'] >= _lim:
        e['state'] = 'skipped'
        e.setdefault('why', 'reached %d attempts without closing' % _lim)
        print("  %s: attempt %d/%d - NOW SKIPPED. Move to the next row." % (key, e['attempts'], _lim))
    else:
        print("  %s: attempt %d/%d" % (key, e['attempts'], _lim))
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
    print("  %s reset - attempts 0/%d" % (key, limit_for(key)))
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
