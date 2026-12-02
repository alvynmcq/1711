"""Check data/echoes.py and play it through as a player would.

The dials hold only people and places named so far (the tag, then each
echo heard). An echo can be tuned when its place and all its people are on
the dials. Prints the chain, each page as it will wrap, and the ledger.

    python3 scripts/echocheck.py [--pages]
"""
import os
import sys
import textwrap

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "data"))
import echoes as E  # noqa: E402

COLS, ROWS = 40, 7
errors = []


def err(msg):
    errors.append(msg)


def wrap(text):
    return textwrap.wrap(text, COLS)


def all_text():
    yield "tag", E.TAG["text"]
    for e in E.ECHOES:
        for p in e["pages"]:
            yield e["id"], p
    for n in E.NOW:
        for p in n["pages"]:
            yield "now/" + n["after"], p
    for pid, (dial, full) in E.PEOPLE.items():
        yield "people/" + pid, dial + " " + full
    for pid, (dial, full) in E.PLACES.items():
        yield "places/" + pid, dial + " " + full


# --- the text ------------------------------------------------------------
for where, text in all_text():
    if "witch" in text.lower():
        err(f"{where}: says 'witch'")
for e in E.ECHOES:
    for i, p in enumerate(e["pages"]):
        if len(wrap(p)) > ROWS:
            err(f"{e['id']} page {i + 1}: {len(wrap(p))} rows (max {ROWS})")
for n in E.NOW:
    for i, p in enumerate(n["pages"]):
        if len(wrap(p)) > ROWS:
            err(f"now/{n['after']} page {i + 1}: {len(wrap(p))} rows")
for pid, (dial, _) in E.PEOPLE.items():
    if len(dial) > 12:
        err(f"person {pid}: dial name '{dial}' over 12")
for pid, (dial, _) in E.PLACES.items():
    if len(dial) > 14:
        err(f"place {pid}: dial name '{dial}' over 14")

# --- the settings ----------------------------------------------------------
ids = {e["id"]: e for e in E.ECHOES}
seen = {}
for e in E.ECHOES:
    if e["month"] not in E.MONTHS:
        err(f"{e['id']}: month {e['month']}")
    if e["time"] not in E.TIMES:
        err(f"{e['id']}: time {e['time']}")
    if e["place"] not in E.PLACES:
        err(f"{e['id']}: place {e['place']}")
    if not 1 <= len(e["people"]) <= E.MAX_PEOPLE:
        err(f"{e['id']}: {len(e['people'])} people")
    for p in e["people"] + e["names"]:
        if p not in E.PEOPLE:
            err(f"{e['id']}: person {p}")
    key = (e["day"], e["month"], e["time"], e["place"], frozenset(e["people"]))
    if key in seen:
        err(f"{e['id']}: same setting as {seen[key]}")
    seen[key] = e["id"]
    for target, _ in e["leads"]:
        if target not in ids:
            err(f"{e['id']}: leads to unknown {target}")


def setting(e):
    names = " ".join(E.PEOPLE[p][0] for p in e["people"])
    return f"{e['day']:02d} {e['month']} {e['time']:<7} {E.PLACES[e['place']][0]:<14} {names}"


# --- play it: tune whatever the dials allow, in data order ----------------
people = set(E.TAG["people"])
places = set(E.TAG["places"])
heard = []
first = E.ECHOES[0]
if not (set(first["people"]) == people and first["place"] in places):
    err("the tag does not tune the first echo")
progress = True
while progress:
    progress = False
    for e in E.ECHOES:
        if e["id"] in heard:
            continue
        if e["place"] in places and set(e["people"]) <= people:
            heard.append(e["id"])
            people |= set(e["names"])
            places |= set(e["places"])
            progress = True
            break
for e in E.ECHOES:
    if e["id"] not in heard:
        missing = [p for p in e["people"] if p not in people]
        err(f"{e['id']}: never tunable (missing {missing or e['place']})")

led = {t for e in E.ECHOES for t, _ in e["leads"]}
unled = [e["id"] for e in E.ECHOES[1:] if e["id"] not in led]

# --- the ledger -----------------------------------------------------------
answers = 0
for row in E.LEDGER:
    for field in ("where", "named"):
        ans = row[field]
        if ans is None:
            continue
        value, shown = ans
        if shown not in heard:
            err(f"ledger {row['accused']} {field}: shown by {shown}, not heard")
        pool = E.PLACES if field == "where" else E.PEOPLE
        if value not in pool:
            err(f"ledger {row['accused']} {field}: {value} unknown")
        answers += 1

# --- report ---------------------------------------------------------------
pages_flag = "--pages" in sys.argv
print("THE TAG:", E.TAG["text"])
print()
for i, eid in enumerate(heard, 1):
    e = ids[eid]
    rows = sum(len(wrap(p)) for p in e["pages"])
    extra = f"  [{len(e['leads'])} leads]" if e["count"] else ""
    print(f"{i}. {eid:<10} {setting(e)}  ({len(e['pages'])} pages, {rows} rows){extra}")
    for t, words in e["leads"]:
        print(f"      -> {t:<10} \"{words}\"")
    if e["names"] or e["places"]:
        new = [E.PEOPLE[p][0] for p in e["names"]] + [E.PLACES[p][0] for p in e["places"]]
        print("      dials gain:", ", ".join(new))
    if pages_flag:
        for p in e["pages"]:
            for line in wrap(p):
                print("        |" + line)
            print()
print()
print("Not pointed to by any lead (left to the player):", ", ".join(unled) or "none")
print(f"Ledger: {answers} answers, confirmed {E.CONFIRM} at a time "
      f"({answers // E.CONFIRM} confirmation(s), {answers % E.CONFIRM} over)")
for row in E.LEDGER:
    w = E.PLACES[row["where"][0]][0] if row["where"] else "(to come)"
    n = E.PEOPLE[row["named"][0]][0] if row["named"] else "(to come)"
    print(f"  {E.PEOPLE[row['accused']][0]:<12} where: {w:<14} named first by: {n}")
print()
if errors:
    print(f"{len(errors)} ERROR(S):")
    for m in errors:
        print("  " + m)
    sys.exit(1)
print("OK")
