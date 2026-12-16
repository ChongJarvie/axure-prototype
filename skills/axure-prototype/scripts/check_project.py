"""Check the manually observed website-to-Axure project coverage manifest."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys


KINDS = {"page", "dialog", "drawer", "tab", "menu", "state"}
SOURCE = {"observed", "inferred", "blocked"}
PROTOTYPE = {"verified", "drawn", "pending", "blocked"}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate key: {key}")
        result[key] = value
    return result


def validate(plan):
    def text(obj, key):
        return isinstance(obj.get(key), str) and bool(obj[key].strip())

    if not isinstance(plan, dict) or not all(text(plan, k) for k in ("scope", "entry")):
        raise ValueError("Provide scope and entry state ID")
    if type(plan.get("target_version")) is not int or plan["target_version"] not in (9, 11):
        raise ValueError("target_version must be 9 or 11")
    if plan.get("fidelity") not in ("wireframe", "high-fidelity"):
        raise ValueError("fidelity must be wireframe or high-fidelity")
    if plan.get("editor") not in ("pending", "opened", "reopened"):
        raise ValueError("editor must be pending, opened, or reopened")
    if not isinstance(plan.get("exclusions"), list) or any(
        not isinstance(item, str) or not item.strip() for item in plan["exclusions"]
    ):
        raise ValueError("exclusions must be a list of nonempty descriptions")
    states, flows = {}, {}
    for section, table, fields in (
        ("states", states, ("label",)),
        ("flows", flows, ("from", "action", "to", "expected")),
    ):
        rows = plan.get(section)
        if not isinstance(rows, list) or not rows:
            raise ValueError(f"{section} must be a nonempty list")
        for i, row in enumerate(rows, 1):
            name = f"{section}[{i}]"
            if not isinstance(row, dict) or not all(text(row, key) for key in ("id", *fields)):
                raise ValueError(f"{name}: missing ID or required description")
            if row["id"] in table:
                raise ValueError(f"{name}: duplicate ID {row['id']}")
            if not text(row, "source") or row["source"] not in SOURCE:
                raise ValueError(f"{name}: unknown source status")
            if not text(row, "prototype") or row["prototype"] not in PROTOTYPE:
                raise ValueError(f"{name}: unknown prototype status")
            if (row["source"] != "observed" or row["prototype"] == "blocked") and not text(row, "note"):
                raise ValueError(f"{name}: explain inferred or blocked coverage in note")
            if section == "states" and (not text(row, "kind") or row["kind"] not in KINDS):
                raise ValueError(f"{name}: unknown state kind")
            table[row["id"]] = row
    if plan["entry"] not in states or states[plan["entry"]]["kind"] != "page":
        raise ValueError("entry must reference a page state")
    for edge in flows.values():
        if edge["from"] not in states or edge["to"] not in states:
            raise ValueError(f"{edge['id']}: flow references an unknown state")
    return states, flows


def reachable(entry, flows):
    outgoing = defaultdict(list)
    for edge in flows:
        outgoing[edge["from"]].append(edge["to"])
    seen, pending = set(), [entry]
    while pending:
        state = pending.pop()
        if state not in seen:
            seen.add(state)
            pending.extend(outgoing[state])
    return seen


def report(plan):
    states, flows = validate(plan)
    gaps = []
    print(f"Scope: {plan['scope']} | RP {plan['target_version']} | {plan['fidelity']}")
    for label, rows in (("States", states), ("Flows", flows)):
        observed = Counter(row["source"] for row in rows.values())
        preview = Counter(row["prototype"] for row in rows.values())
        print(f"{label}: {observed['observed']}/{len(rows)} observed, "
              f"{preview['verified']}/{len(rows)} preview verified")
        for name, row in rows.items():
            if row["source"] != "observed" or row["prototype"] != "verified":
                note = f" ({row['note']})" if row.get("note") else ""
                gaps.append(f"{name}: source={row['source']}, prototype={row['prototype']}{note}")
    reachable_states = reachable(plan["entry"], flows.values())
    for name in sorted(states.keys() - reachable_states):
        gaps.append(f"{name}: no path from entry")
    if plan["editor"] != "reopened":
        gaps.append("Editor: final .rp has not been saved and reopened")
    for gap in gaps:
        print(f"GAP {gap}")
    for excluded in plan["exclusions"]:
        print(f"OUT OF SCOPE {excluded}")
    return gaps


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--require-complete", action="store_true",
                        help="Fail if the declared scope contains any gaps")
    parser.add_argument("--rp", type=Path, help="Final .rp file for the completion check")
    args = parser.parse_args()
    if args.require_complete and args.rp is None:
        parser.error("--require-complete requires --rp")
    try:
        plan = json.loads(args.manifest.read_text(encoding="utf-8-sig"),
                          object_pairs_hook=unique_object)
        gaps = report(plan)
        if args.rp is not None and (args.rp.suffix.lower() != ".rp" or
                                    not args.rp.is_file() or args.rp.stat().st_size == 0):
            raise ValueError("--rp must point to a nonempty .rp file")
    except (ValueError, OSError) as error:
        print(error, file=sys.stderr)
        return 2
    return 1 if args.require_complete and gaps else 0


if __name__ == "__main__":
    sys.exit(main())
