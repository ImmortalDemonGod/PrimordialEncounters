"""Validate JPL source bytes and select training passes using metadata alone."""

import hashlib
import json
import math
from datetime import datetime, timedelta

import spiceypy as sp


def digest(path):
    """Hash one frozen input."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_inputs(config, root):
    """Reject drift before loading kernels or interpreting observations."""
    cfg = json.loads(config.read_text())
    sp.kclear()
    for name, expected in cfg["files"].items():
        path = root / name
        if digest(path) != expected:
            raise ValueError(f"source drift: {name}")
        if path.suffix in {".tls", ".bpc", ".bsp"}:
            sp.furnsh(str(path))
    if cfg["training_year"] != 2007:
        raise ValueError("Only the frozen training pilot is permitted")
    return cfg


def parse_pass(line, number):
    """Correct the reception tag once while preserving the measured interval."""
    mission, tx, rx, y, mon, d, clock, us, tag = line.split()
    utc = datetime.strptime(f"{y} {mon} {d} {clock}", "%Y %b %d %H:%M:%S")
    correction = 77 if rx in {"24", "25", "26"} else 0
    if int(tag) != correction or tx != rx or mission not in {"5", "6"}:
        raise ValueError("unexpected tag, station or mission")
    if not 1e8 < float(us) < 4e9:
        raise ValueError("invalid round trip microseconds")
    corrected = utc - timedelta(microseconds=correction)
    return {
        "mission": mission,
        "tx": tx,
        "rx": rx,
        "original": utc.isoformat(),
        "utc": corrected.isoformat(timespec="microseconds"),
        "us": float(us),
        "tag": correction,
        "line": number,
    }


def inventory(root, cfg):
    """Restrict the reserved interval to schema checks and total counts."""
    rows = []
    counts = {}
    seen = set()
    for file in sorted(root.glob("*range*.txt")):
        source = cfg["files"][file.name]
        counts[file.name] = 0
        for n, line in enumerate(file.read_text().splitlines(), 1):
            if not line.strip() or line.startswith("#"):
                continue
            row = parse_pass(line, n)
            key = (row["mission"], row["rx"], row["utc"])
            if key in seen:
                raise ValueError("duplicate pass")
            seen.add(key)
            counts[file.name] += 1
            if row["utc"][:4] == "2007":
                rows.append(dict(row, source=source))
    if sorted(counts.values()) != [1993, 7328]:
        raise ValueError("wrong input counts")
    return sorted(rows, key=lambda x: (x["utc"], x["line"])), counts


def select(rows, cfg):
    """Freeze monthly quotas using corrected UTC and geometric elongation."""
    slots = {}
    selected = []
    for row in rows:
        if not row["utc"].startswith("2007-"):
            raise ValueError("outside training year")
        et = sp.str2et(row["utc"])
        sun, mars = [sp.spkpos(b, et, "J2000", "NONE", "399")[0] for b in ("10", "4")]
        angle = math.degrees(sp.vsep(sun, mars))
        key = row["mission"], row["utc"][:7]
        if angle < cfg["min_elongation"] or slots.get(key, 0) >= cfg["max_per_month"]:
            continue
        slots[key] = slots.get(key, 0) + 1
        selected.append(dict(row, et=et, elongation=angle))
    check_selection(selected)
    return selected


def check_selection(rows):
    """Fail closed on insufficient coverage."""
    if len(rows) < 24 or len({r["rx"] for r in rows}) < 3:
        raise ValueError("insufficient stations or passes")
    if (
        len({r["mission"] for r in rows}) != 2
        or len({r["utc"] < "2007-07-01" for r in rows}) != 2
    ):
        raise ValueError("insufficient time or mission coverage")
