"""Prepare anonymous ballots and count cumulative votes. Uses only Python's standard library."""
import argparse
import json
import random
import sys
from pathlib import Path


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Doppelter Schlüssel: {key}")
        result[key] = value
    return result


def read(path):
    obj = json.loads(Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    if not isinstance(obj, dict) or not obj:
        raise ValueError(f"Ein befülltes JSON-Objekt fehlt in {path}")
    return obj


def prepare(options, jurors=3, budget=5):
    if jurors < 1 or budget < 1 or not options:
        raise ValueError("Jury, Budget und Optionsliste müssen positiv bzw. befüllt sein.")
    used = set()
    for key, text in options.items():
        if not isinstance(text, str) or not text.strip():
            raise ValueError(f"Kein Wahltext für {key}")
        for ref in key.split("+"):
            if not ref.strip() or ref != ref.strip() or ref in used:
                raise ValueError(f"Leere, ungültige oder wiederholte Herkunft: {ref!r}")
            used.add(ref)
    if len(set(t.strip() for t in options.values())) != len(options):
        raise ValueError("Identische Wahltexte. Bitte Zusammenlegung oder Abgrenzung prüfen.")
    keys = list(options)
    random.shuffle(keys)
    source = {f"P{i:02d}": key for i, key in enumerate(keys, 1)}
    ids = list(source)
    random.shuffle(ids)
    # Rotate whole blocks so every proposal moves between early and late positions.
    orders = {}
    for i in range(jurors):
        offset = i * len(ids) // jurors if len(ids) >= jurors else i % len(ids)
        orders[f"J{i+1}"] = ids[offset:] + ids[:offset]
    return {"budget": budget, "source": source, "orders": orders,
            "texts": {p: options[key] for p, key in source.items()}}


def validate(plan):
    budget, texts, orders = plan["budget"], plan["texts"], plan["orders"]
    if type(budget) is not int or budget < 1 or not texts or not orders:
        raise ValueError("Ungültiger Plan.")
    if set(texts) != set(plan["source"]) or any(
        len(order) != len(texts) or set(order) != set(texts) for order in orders.values()
    ):
        raise ValueError("Die Wahlzettel enthalten unterschiedliche Optionen.")


def ballot(plan, juror):
    validate(plan)
    return {"budget": plan["budget"],
            "options": {p: plan["texts"][p] for p in plan["orders"][juror]}}


def tally(plan, votes):
    validate(plan)
    if set(votes) != set(plan["orders"]):
        raise ValueError("Jury stimmt nicht mit Plan überein. Ausfälle ausdrücklich als null angeben.")
    active = {j: v for j, v in votes.items() if v is not None}
    if not active:
        raise ValueError("Keine gültigen Stimmen vorhanden.")
    for j, v in active.items():
        if not isinstance(v, dict) or set(v).difference(plan["texts"]):
            raise ValueError(f"{j}: Unbekannte ID oder falsches Format.")
        if any(type(n) is not int or n < 1 for n in v.values()) or sum(v.values()) != plan["budget"]:
            raise ValueError(f"{j}: Nur positive ganze Stimmen, Summe genau {plan['budget']}.")
    rows = []
    for p, src in plan["source"].items():
        counts = {j: v.get(p, 0) for j, v in active.items()}
        rows.append({"id": p, "source": src, "votes": counts, "total": sum(counts.values()),
                     "support": sum(n > 0 for n in counts.values())})
    rows.sort(key=lambda r: -r["total"])
    previous = rank = None
    for i, row in enumerate(rows, 1):
        if row["total"] != previous:
            rank, previous = i, row["total"]
        row["rank"] = rank if row["total"] else None
    without = {}
    if len(active) > 1:
        for j in active:
            scores = {r["id"]: r["total"] - r["votes"][j] for r in rows}
            best = max(scores.values())
            without[j] = [p for p, n in scores.items() if n == best]
    return {"missing": [j for j in votes if j not in active], "voters": len(active),
            "total": sum(r["total"] for r in rows), "leaders_without": without, "rows": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    prep = commands.add_parser("prepare")
    prep.add_argument("options")
    prep.add_argument("plan")
    prep.add_argument("--jurors", type=int, default=3)
    prep.add_argument("--budget", type=int, default=5)
    for name, param in (("ballot", "juror"), ("tally", "votes")):
        cmd = commands.add_parser(name)
        cmd.add_argument("plan")
        cmd.add_argument(param)
    args = parser.parse_args()
    try:
        if args.action == "prepare":
            plan = prepare(read(args.options), args.jurors, args.budget)
            with Path(args.plan).open("x", encoding="utf-8") as file:
                json.dump(plan, file, ensure_ascii=False, indent=2)
            output = {"options": len(plan["texts"]), "jury": list(plan["orders"]),
                      "budget": args.budget}
        elif args.action == "ballot":
            output = ballot(read(args.plan), args.juror)
        else:
            output = tally(read(args.plan), read(args.votes))
        print(json.dumps(output, ensure_ascii=False))
    except (KeyError, TypeError, ValueError, OSError, AttributeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
