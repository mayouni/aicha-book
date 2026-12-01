#!/usr/bin/env python3
"""Read the facts the book states as numbers, from Aicha at the pin, into data/facts.json.

    python tools/book_facts.py

A page writes a count as a token, {{n:guards.count}}, and the build fills it from data/facts.json: no count is typed in
a chapter. Two kinds of fact are read here. A count the snapshot shows is counted from its files (the guards, the
deliberate faults, the golden questions, the folders, the lines of the program). A measure (a time, a score of a court,
a size) is read from doc/measures.json of Aicha at the pin, the file where its desk records what it measured, on which
day and on which machine. A fact that cannot be read is written null, and the build then fails on the token that names
it.
"""
import json
import re
import sys

from book_common import PIN, save_json, snapshot


def count_lines(path, pattern):
    return len(re.findall(pattern, path.read_text(encoding="utf-8").replace("\r", ""), re.M))


def main():
    snap = snapshot()
    facts = {}
    measures = snap / "doc" / "measures.json"
    if measures.is_file():
        for key, value in json.loads(measures.read_text(encoding="utf-8")).items():
            facts[key] = value
    guards = sorted(p for p in (snap / "guards").glob("*.haro") if p.stem not in ("faults", "live_models"))
    facts["guards.count"] = len(guards)
    facts["faults.count"] = count_lines(snap / "guards" / "faults.txt", r"^= ")
    folders = sorted(p.parent for p in list(snap.glob("samples/*/aicha.zpia")) + list(snap.glob("campaign/*/aicha.zpia"))
                     if p.parent.name != "broken")
    facts["folders.count"] = len(folders)
    facts["golden.questions"] = sum(count_lines(g, r"^Q:") for f in folders for g in f.glob("goldens/*.txt") if g.name != "intents.txt")
    facts["program.lines"] = len((snap / "aicha.haro").read_text(encoding="utf-8").split("\n"))
    # the size of the program's file as the Windows download holds it: its text, with two characters at each line end
    program = (snap / "aicha.haro").read_bytes().replace(b"\r\n", b"\n")
    facts["program.bytes"] = len(program) + program.count(b"\n")
    facts["pin.short"] = PIN[:7]
    save_json("facts.json", dict(sorted(facts.items())))
    missing = [k for k, v in facts.items() if v is None]
    print(f"facts: {len(facts)} read from Aicha at {PIN[:7]}" + (f"; null: {missing}" if missing else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
