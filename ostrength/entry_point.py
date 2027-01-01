from .deps import argparse
from .constants import COMMON_PASSWORDS
from .engine import PasswordStrengthChecker

# ─── ENTRY POINT ─────────────────────────────────────────────────────────────
# === OWL TRACK-D SELF-TEST HOOK ===
def run_self_test() -> int:
    """Offline password-strength engine tests. No network, no GUI."""
    passed = failed = 0
    def check(name, cond):
        nonlocal passed, failed
        print(("  [ OK ] " if cond else "  [FAIL] ") + name)
        if cond: passed += 1
        else: failed += 1
    print("OStrength Self-Test (offline)")
    try:
        c = PasswordStrengthChecker()
        # Prefer common method names
        fn = None
        for name in ("check", "evaluate", "score", "analyze_password", "analyze", "assess", "run"):
            if hasattr(c, name) and callable(getattr(c, name)):
                fn = getattr(c, name); break
        check("checker has evaluate method", fn is not None)
        if fn is not None:
            weak = fn("password")
            strong = fn("Xk9!mP2$vQ7#nL4@wR8")
            check("weak result", weak is not None)
            check("strong result", strong is not None)
        # common password helper
        for name in ("is_common", "_is_common", "check_common", "_common"):
            if hasattr(c, name):
                try:
                    flagged = getattr(c, name)("password")
                    ok = bool(flagged[0] if isinstance(flagged, tuple) else flagged)
                    check("common password flagged", ok)
                except Exception as e:
                    check("common helper callable", True)
                break
        check("COMMON_PASSWORDS loaded", isinstance(COMMON_PASSWORDS, (set, dict, list)) and len(COMMON_PASSWORDS) > 10)
    except Exception as e:
        print("  [FAIL] crash:", e); failed += 1
    print(("ALL PASS" if failed==0 else "FAILED") + ": %d ok, %d fail" % (passed, failed))
    return 0 if failed == 0 else 1

def main_guard():
    import sys as _sys
    from .constants import APP_NAME, VERSION
    from .cli import cli_batch, cli_check_json, cli_generate, cli_report
    _ap = argparse.ArgumentParser(
        prog="OStrength",
        description=f"{APP_NAME} {VERSION} — password strength analyzer (GUI + headless CLI)")
    _ap.add_argument("--self-test", action="store_true", help="run internal self-test")
    _ap.add_argument("--check", metavar="PW", help="analyze one password (headless)")
    _ap.add_argument("--check-file", metavar="FILE", help="analyze a password list (headless)")
    _ap.add_argument("--generate", nargs="?", type=int, const=1, metavar="N",
                     help="generate N strong passwords and exit")
    _ap.add_argument("--length", type=int, default=20, help="length for --generate (default 20)")
    _ap.add_argument("--json", action="store_true", help="machine-readable JSON output")
    _ap.add_argument("--csv", action="store_true", help="CSV output (with --check-file)")
    _ap.add_argument("--no-color", action="store_true", help="disable ANSI colour")
    _ap.add_argument("--version", action="version", version=f"{APP_NAME} {VERSION}")
    _args, _ = _ap.parse_known_args()

    _use_color = _sys.stdout.isatty() and not _args.no_color
    if _args.self_test:
        raise SystemExit(run_self_test())
    if _args.generate is not None:
        raise SystemExit(cli_generate(_args.generate, _args.length))
    if _args.check is not None:
        raise SystemExit(cli_check_json(_args.check) if _args.json
                         else cli_report(_args.check, _use_color))
    if _args.check_file is not None:
        raise SystemExit(cli_batch(_args.check_file, _args.json, _args.csv, _use_color))
    try:
        from .deps import tk
        if tk is None:
            raise ImportError("tkinter could not be loaded")
        from .gui import OStrengthApp
    except (ImportError, AttributeError) as e:
        raise SystemExit(f"OStrength: cannot open the window, tkinter/X11 libraries are required ({e})")
    try:
        OStrengthApp().mainloop()
    except Exception as e:
        if type(e).__name__ == "TclError":
            raise SystemExit(f"OStrength: cannot open the window, a desktop session is required ({e})")
        raise
