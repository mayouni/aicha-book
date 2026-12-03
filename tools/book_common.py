"""What the book's tools share: the sources, their runs, and the snapshot of Aicha they run against.

Lineage: adapted from the Zayn book's tools/book_common.py (zayn-book 1803b00), which adapted the Softanza book's. Kept as
they were: ROOT, SRC, DATA, CACHE, FENCE, now, stamp, read_source, sources, structure, block_hash, load_json, save_json.
Changed: the snapshot of the Zayn repository is replaced by a snapshot of the Aicha repository at the pin, and the Zayn
declarations by the runs of the Aicha program.

Aicha is never run in its working folder: that tree changes every day. The runner exports the tree at the pinned commit
into .cache/ (git archive, which reads the repository's history and writes nothing in it) and runs there, each chapter in
a fresh copy. Two things of the machine are named by environment variables and never written in a file of this
repository: AICHA_REPO, the folder of the Aicha repository, and HARO, the runtime that runs the program.
"""
import datetime
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import tarfile

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
DATA = ROOT / "data"
CACHE = ROOT / ".cache"
# THE PIN: the commit of the Aicha repository this book runs against. A commit, never a branch. Moving the pin is a
# decision with a row in DECISIONS.md, followed by a full run.
PIN = "30f101ae4cff9e93c5f266915da4100c016a5a4d"

FENCE = re.compile(r"(?ms)^```([^\n]*)\n(.*?)^```[ \t]*$")
RUN_TAG = "aicha"
VERBS = ("check", "compile", "graph", "ask", "data", "talk", "turns", "goldens", "among", "heads", "court", "hear", "read", "say", "reaches")
# what a run may need of the machine, and the variable that names it; a run that names none is given none of them
NEEDS = {"model": "STZ_MODELS_DIR", "ear": "STZ_MODELS_DIR", "door": "STZ_DOOR_DIR", "eye": "STZ_ENGINE_DIR"}
OFF = ("STZ_MODELS_DIR", "STZ_DOOR_DIR", "STZ_ENGINE_DIR", "AICHA_SERVICE_KEY")


def now():
    """One reading of the clock, never composed."""
    return datetime.datetime.now().astimezone()


def stamp(t):
    """A clock reading as the book prints it: date, minute and the offset from UTC."""
    z = t.strftime("%z")
    return t.strftime("%Y-%m-%d %H:%M ") + "UTC" + (z[:3] + ":" + z[3:] if z else "")


def day(t):
    """A date written in full, as the house writes dates."""
    return f"{t.day} {t.strftime('%B %Y')}"


def read_source(path):
    """Front matter (a dict) and body (Markdown) of one chapter file."""
    text = path.read_text(encoding="utf-8").replace("\r", "")
    if not text.startswith("---\n"):
        raise SystemExit(f"{path}: no front matter")
    _, fm, body = text.split("---\n", 2)
    meta = yaml.safe_load(fm) or {}
    for key in ("id", "number", "title", "status"):
        if key not in meta:
            raise SystemExit(f"{path}: front matter has no '{key}'")
    return meta, body.lstrip("\n")


def sources(lang):
    """The chapter files of one language, in book order: the preface, the chapters, then the appendices by letter."""
    d = SRC / lang
    if not d.exists():
        return []
    out = [(p, *read_source(p)) for p in sorted(d.glob("*.md"))]
    return sorted(out, key=lambda r: (1 if r[1].get("appendix") else 0, str(r[1].get("appendix") or ""), r[1]["number"]))


def structure():
    return yaml.safe_load((SRC / "structure.yaml").read_text(encoding="utf-8"))


def block_hash(text):
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


def load_json(name, default=None):
    p = DATA / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def save_json(name, data):
    DATA.mkdir(exist_ok=True)
    (DATA / name).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


# --------------------------------------------------------------------------- the runs a chapter prints

def run_blocks(body):
    """Every ```aicha fence of a chapter, in order. Its first line is the command as a person types it, `> aicha <verb> ...`.
    For `talk`, each further line that begins `> ` is a line the person types. Every other line is a line the program
    must print, in that order; `â€¦` inside a line stands for any run of characters, a line that is only `â€¦` for some lines
    left out, and a last line `exit: N` for the exit code. After `aicha`, the info string may say what the run needs of the
    machine: needs=model, needs=ear, needs=eye, needs=door (several with commas). A block's hash covers its text and its needs."""
    out = []
    for m in FENCE.finditer(body):
        info = m.group(1).strip().split()
        if not info or info[0].lower() != RUN_TAG:
            continue
        needs = []
        for w in info[1:]:
            if w.lower().startswith("needs="):
                needs += [n for n in w.split("=", 1)[1].lower().split(",") if n]
        lines = m.group(2).rstrip("\n").split("\n")
        command, typed, expected, code = None, [], [], None
        for k, line in enumerate(lines):
            s = line.rstrip()
            if k == 0:
                command = s[2:].strip() if s.startswith("> ") else None
            elif s.startswith("> "):
                typed.append(s[2:])
            elif re.match(r"^exit:\s*\d+$", s.strip()):
                code = int(re.findall(r"\d+", s)[0])
            elif s.strip():
                expected.append(s)
        out.append({"text": m.group(2).rstrip("\n"), "command": command, "typed": typed, "expected": expected, "exit": code,
                    "needs": needs, "hash": block_hash("aicha\n" + ",".join(sorted(needs)) + "\n" + m.group(2)),
                    "start": m.start(), "end": m.end()})
    return out


# --------------------------------------------------------------------------- Aicha, pinned

def env_path(name, what):
    v = os.environ.get(name, "").strip()
    if not v:
        raise SystemExit(f"the environment variable {name} is not set: it names {what}")
    p = pathlib.Path(v)
    if not p.exists():
        raise SystemExit(f"the environment variable {name} names a place that is not there")
    return p


def git(*args):
    repo = env_path("AICHA_REPO", "the folder of the Aicha repository")
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8",
                          errors="replace", check=True).stdout.strip()


def snapshot():
    """The tree of Aicha at the pin, exported once into .cache/ and never changed there."""
    snap = CACHE / f"aicha-{PIN[:12]}"
    if (snap / "aicha.haro").exists():
        return snap
    repo = env_path("AICHA_REPO", "the folder of the Aicha repository")
    CACHE.mkdir(exist_ok=True)
    tar = CACHE / f"aicha-{PIN[:12]}.tar"
    done = subprocess.run(["git", "-C", str(repo), "archive", "--format=tar", "-o", str(tar), PIN], capture_output=True, text=True)
    if done.returncode != 0:
        raise SystemExit(f"the pin {PIN[:12]} could not be exported from the Aicha repository: {done.stderr.strip()}")
    if snap.exists():
        shutil.rmtree(snap)
    with tarfile.open(tar) as t:
        t.extractall(snap, filter="data")
    tar.unlink()
    return snap


def fresh_copy(snap, name):
    """A copy of the snapshot for one chapter's runs: what the program writes there stays there."""
    copy = CACHE / "run" / name
    if copy.exists():
        shutil.rmtree(copy)
    shutil.copytree(snap, copy)
    return copy


def file_lines(snap, rel, first=None, last=None):
    """Lines of a file of Aicha at the pin, as written; None when the file or the lines are not there."""
    p = snap / rel
    if not p.is_file() or snap not in p.resolve().parents:
        return None
    lines = p.read_text(encoding="utf-8").replace("\r", "").rstrip("\n").split("\n")
    if first is None:
        return 1, len(lines), lines
    if first < 1 or last > len(lines) or first > last:
        return None
    return first, last, lines[first - 1:last]
