from __future__ import annotations

import csv
import json
import sys
from collections import Counter

from .constants import APP_NAME, VERSION
from .engine import PasswordStrengthChecker
from .utils import generate_password

# ═══════════════════════════════════════════════════════════════════════════════
#  HEADLESS CLI  (v2.0 — scriptable, no display required)
# ═══════════════════════════════════════════════════════════════════════════════

_LEVEL_ANSI = {"CRITICAL": "91;1", "WEAK": "93", "MEDIUM": "96", "STRONG": "92;1"}


def _c(text: str, code: str, use_color: bool) -> str:
    return f"\033[{code}m{text}\033[0m" if use_color else text


def _exit_for(level: str) -> int:
    return {"STRONG": 0, "MEDIUM": 0, "WEAK": 1, "CRITICAL": 2}.get(level, 1)


def cli_report(password: str, use_color: bool = True) -> int:
    checker = PasswordStrengthChecker()
    level, checks, meta = checker.assess(password)
    code = _LEVEL_ANSI.get(level, "97")
    print(f"  Length   : {len(password)} characters")
    print(f"  Verdict  : {_c(level, code, use_color)}")
    print(f"  Entropy  : {meta.get('entropy_bits', 0):.1f} bits  ({meta.get('entropy_grade', '')})")
    print(f"  Offline  : {meta.get('offline_time', '?')}")
    print(f"  Online   : {meta.get('online_time', '?')}")
    failed = [ch for ch in checks if not ch.get("ok")]
    if failed:
        print("  Issues:")
        for ch in failed:
            print("    " + _c("x", "91", use_color) + f" {ch['criterion']} — {ch['details']}")
    for n in meta.get("notes", [])[:6]:
        print("    " + _c("->", "96", use_color) + f" {n}")
    return _exit_for(level)


def cli_check_json(password: str) -> int:
    checker = PasswordStrengthChecker()
    level, checks, meta = checker.assess(password)
    print(json.dumps({
        "length": len(password),
        "level": level,
        "entropy_bits": round(meta.get("entropy_bits", 0), 1),
        "checks": checks,
        "meta": meta,
    }, indent=2))
    return _exit_for(level)


def cli_batch(path: str, as_json: bool, as_csv: bool, use_color: bool = True) -> int:
    checker = PasswordStrengthChecker()
    try:
        with open(path, encoding="utf-8", errors="ignore") as f:
            pws = [ln.rstrip("\r\n") for ln in f if ln.strip()]
    except OSError as e:
        print(f"[x] Cannot read {path}: {e}", file=sys.stderr)
        return 1
    if not pws:
        print("[x] No passwords in file.", file=sys.stderr)
        return 1

    rows, dist, total_bits = [], Counter(), 0.0
    for pw in pws:
        level, _checks, meta = checker.assess(pw)
        bits = round(meta.get("entropy_bits", 0), 1)
        dist[level] += 1
        total_bits += bits
        rows.append({"length": len(pw), "level": level, "entropy_bits": bits})

    if as_json:
        print(json.dumps({"tool": APP_NAME, "version": VERSION, "total": len(pws),
                          "distribution": dict(dist),
                          "avg_entropy_bits": round(total_bits / len(pws), 1),
                          "results": rows}, indent=2))
        return 0
    if as_csv:
        w = csv.writer(sys.stdout)
        w.writerow(["index", "length", "level", "entropy_bits"])
        for i, r in enumerate(rows, 1):
            w.writerow([i, r["length"], r["level"], r["entropy_bits"]])
        return 0

    order = ["CRITICAL", "WEAK", "MEDIUM", "STRONG"]
    print(f"  Analyzed {len(pws)} passwords from {path}\n")
    for lvl in order:
        n = dist.get(lvl, 0)
        pct = 100 * n / len(pws)
        bar = "#" * int(pct / 4)
        print(f"  {_c(lvl.ljust(9), _LEVEL_ANSI.get(lvl, '97'), use_color)} {n:>6} ({pct:4.1f}%) {bar}")
    print(f"\n  Average entropy: {total_bits / len(pws):.1f} bits")
    weak = dist.get("CRITICAL", 0) + dist.get("WEAK", 0)
    print(f"  Weak or critical: {weak} ({100*weak/len(pws):.1f}%)")
    return 0


def cli_generate(count: int, length: int) -> int:
    for _ in range(max(1, count)):
        print(generate_password(length=length))
    return 0
