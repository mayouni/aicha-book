#!/usr/bin/env python3
"""Run the book: every command line a chapter prints is given to the Aicha program at the pin, and what the program
prints is set against what the chapter prints under the command.

    python tools/book_run.py            # run the chapters whose runs changed or never ran; keep the others' records
    python tools/book_run.py --all      # run every chapter again

Lineage: the discipline of the Zayn book's tools/book_run.py (one record per block, a verdict per block, exit status 1
on a broken promise); the runs themselves are this book's.

A chapter's runs are made in order, in a fresh copy of the snapshot, so that what the program was told in one run is
known in the next of the same chapter, and in no other chapter. A run that names no need is given no model, no ear and
no door, whatever the machine holds. A run that names a need the machine does not answer stops the build, by name.
Writes data/book-run.json. Exit status: 0 when every promise is kept, 1 when one is broken.
"""
import hashlib
import os
import re
import shlex
import subprocess
import sys

from book_common import (NEEDS, OFF, PIN, VERBS, day, env_path, fresh_copy, load_json, now, run_blocks, save_json, snapshot,
                         sources, stamp)


def matches(expected, got):
    """True when the printed line is the expected one; `…` in the expected line stands for any run of characters."""
    if "…" not in expected:
        return expected == got
    return re.fullmatch(".*".join(re.escape(part) for part in expected.split("…")), got) is not None


def judge(block, output, code):
    """The promise of a block against what the program printed: its lines in order, and its exit code when it states one."""
    got = [l.rstrip() for l in output.replace("\r", "").split("\n")]
    at = 0
    for line in block["expected"]:
        want = line.rstrip()
        if want.strip() == "…":
            continue
        while at < len(got) and not matches(want, got[at]):
            at += 1
        if at == len(got):
            return "differs", f"the program did not print, in its place: {want}"
        at += 1
    if block["exit"] is not None and block["exit"] != code:
        return "differs", f"the exit code was {code}, the page states {block['exit']}"
    return "kept", ""


def run_one(block, copy, haro):
    if not block["command"] or not block["command"].startswith("aicha "):
        return {"verdict": "differs", "why": "a run opens with a line '> aicha <verb> ...'", "exit": None}
    args = shlex.split(block["command"][len("aicha "):], posix=True)
    if not args or args[0] not in VERBS:
        return {"verdict": "differs", "why": f"'{args[0] if args else ''}' is no verb of the program", "exit": None}
    env = {k: v for k, v in os.environ.items() if k not in OFF}
    for need in block["needs"]:
        var = NEEDS.get(need)
        if var is None:
            raise SystemExit(f"a run names the need '{need}': the needs are {', '.join(NEEDS)}")
        if not os.environ.get(var, "").strip():
            raise SystemExit(f"the run '{block['command']}' needs {need}: set the environment variable {var}")
        env[var] = os.environ[var]
        if os.environ.get("STZ_ENGINE_DIR"):
            env["STZ_ENGINE_DIR"] = os.environ["STZ_ENGINE_DIR"]
    typed = "".join(line + "\n" for line in block["typed"])
    done = subprocess.run([str(haro), str(copy / "aicha.haro"), *args], cwd=copy, input=typed, capture_output=True,
                          text=True, encoding="utf-8", errors="replace", env=env, timeout=600)
    verdict, why = judge(block, done.stdout, done.returncode)
    rec = {"verdict": verdict, "exit": done.returncode}
    if verdict != "kept":
        rec["why"] = why
        rec["printed"] = done.stdout.replace("\r", "")[-4000:]
    return rec


def main():
    everything = "--all" in sys.argv
    haro = env_path("HARO", "the runtime that runs the Aicha program")
    snap = snapshot()
    t = now()
    old = load_json("book-run.json", {}) or {}
    same_pin = (old.get("run", {}).get("aicha") or {}).get("commit") == PIN
    chapters, broken = {}, 0
    for path, meta, body in sources("en"):
        key = f"en/{path.stem}"
        blocks = run_blocks(body)
        hashes = [b["hash"] for b in blocks]
        before = old.get("chapters", {}).get(key)
        if before and same_pin and not everything and [b.get("hash") for b in before["blocks"]] == hashes:
            chapters[key] = before
        else:
            copy = fresh_copy(snap, path.stem) if blocks else None
            recs = []
            for b in blocks:
                rec = run_one(b, copy, haro)
                recs.append({"hash": b["hash"], "command": b["command"], **rec})
            chapters[key] = {"blocks": recs, "runnable": len(recs), "kept": sum(r["verdict"] == "kept" for r in recs),
                             "ran": day(t), "stamp": stamp(t)}
            if blocks:
                print(f"  {key}: {chapters[key]['kept']} of {len(recs)} runs answered as printed")
        for r in chapters[key]["blocks"]:
            if r["verdict"] != "kept":
                broken += 1
                print(f"  BROKEN {key}: {r['command']}\n         {r.get('why', '')}")
    save_json("book-run.json", {
        "run": {"date": day(t), "stamp": stamp(t), "aicha": {"commit": PIN, "short": PIN[:7]},
                "haro": {"sha256": hashlib.sha256(haro.read_bytes()).hexdigest()[:16]}},
        "chapters": chapters})
    total = sum(c["runnable"] for c in chapters.values())
    kept = sum(c["kept"] for c in chapters.values())
    print(f"book run: {kept} of {total} runs answered as printed, at Aicha {PIN[:7]}")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
