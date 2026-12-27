

from .deps import Counter, math, re
from .constants import COMMON_PASSWORDS, KEYBOARD_PATTERNS, LEET_MAP
from .utils import _entropy_grade, _human_time

# ═══════════════════════════════════════════════════════════════════════════════
#  ANALYSIS ENGINE
# ═══════════════════════════════════════════════════════════════════════════════

class PasswordStrengthChecker:
    """
    Professional password analyser:
      ► Shannon entropy (total bits)
      ► Charset-based guesses with multi-layer penalties
      ► Sequence / repeat / keyboard / common-password detection
      ► Leet-speak normalisation (extended)
      ► Character class distribution analysis
      ► Positional weakness detection (starts/ends with common chars)
      ► Crack-time estimate (3 attack scenarios)
      ► Detailed scoring rubric
    """

    ONLINE_RATE    = 100          # guesses/sec — rate-limited login
    OFFLINE_RATE   = 1e10         # guesses/sec — offline GPU (bcrypt-like)
    CLUSTER_RATE   = 1e13         # guesses/sec — GPU cluster (MD5/NTLM)

    def __init__(self, min_length: int = 12):
        self.min_length = min_length

    # ── entropy & charset ─────────────────────────────────────────────────────
    def _shannon_entropy(self, s: str) -> float:
        if not s: return 0.0
        counts = Counter(s)
        n = len(s)
        return sum(-(counts[c]/n) * math.log2(counts[c]/n) for c in counts) * n

    def _charset_size(self, s: str) -> int:
        size = 0
        if re.search(r"[a-z]", s): size += 26
        if re.search(r"[A-Z]", s): size += 26
        if re.search(r"\d",    s): size += 10
        if re.search(r"[ ]",   s): size += 1
        sym = re.findall(r"[^\w ]", s)
        if sym:
            unique_sym = len(set(sym))
            size += min(32, max(unique_sym, 8))
        return max(size, 1)

    def _char_distribution(self, s: str) -> dict:
        return {
            "lower":   len(re.findall(r"[a-z]", s)),
            "upper":   len(re.findall(r"[A-Z]", s)),
            "digit":   len(re.findall(r"\d", s)),
            "symbol":  len(re.findall(r"[^\w]", s)),
            "space":   s.count(" "),
            "unique":  len(set(s)),
        }

    # ── pattern detection ─────────────────────────────────────────────────────
    def _is_sequential(self, s: str) -> tuple:
        if len(s) < 3: return False, None
        low = s.lower()
        for w in range(4, min(8, len(low) + 1)):
            for i in range(len(low) - w + 1):
                sub = low[i:i+w]
                if (sub.isdigit() or sub.isalpha()):
                    if all(ord(sub[j+1]) == ord(sub[j]) + 1 for j in range(len(sub)-1)):
                        return True, sub
                    if all(ord(sub[j+1]) == ord(sub[j]) - 1 for j in range(len(sub)-1)):
                        return True, sub
        return False, None

    def _has_repeats(self, s: str) -> tuple:
        if len(s) < 3: return False, None
        m = re.search(r"(.)\1\1+", s)
        if m: return True, m.group()
        m = re.search(r"(.{2,4})\1\1+", s)
        if m: return True, m.group()
        return False, None

    def _normalize_leet(self, s: str) -> str:
        return s.lower().translate(LEET_MAP)

    def _is_common(self, s: str) -> tuple:
        low  = s.lower()
        norm = self._normalize_leet(s)
        if low in COMMON_PASSWORDS:  return True, "exact match"
        if norm in COMMON_PASSWORDS: return True, "leet-speak variant"
        for w in COMMON_PASSWORDS:
            if w in low:  return True, f"contains '{w}'"
            if w in norm: return True, f"contains leet '{w}'"
        return False, None

    def _has_keyboard(self, s: str) -> tuple:
        low  = s.lower()
        norm = self._normalize_leet(s)
        for p in KEYBOARD_PATTERNS:
            if p in low:  return True, p
            if p in norm: return True, p
        return False, None

    def _positional_weakness(self, s: str) -> list:
        issues = []
        if re.match(r"^\d+", s) and re.search(r"\d+$", s):
            issues.append("Digits only at start/end")
        if re.match(r"^[A-Z]", s) and s[1:].islower():
            issues.append("Simple capitalisation (Title Case)")
        if re.search(r"[!@#$%^&*1-9]$", s):
            issues.append("Common suffix character (!, @, 1…9)")
        return issues

    # ── guesses estimate ──────────────────────────────────────────────────────
    def _estimate_guesses(self, s: str) -> float:
        _CAP = 1e300  # keep the result finite so JSON stays valid and no overflow
        try:
            base = float(self._charset_size(s)) ** float(len(s))
        except OverflowError:
            base = _CAP
        base = min(base, _CAP)
        penalty = 1.0
        seq, _  = self._is_sequential(s)
        rep, _  = self._has_repeats(s)
        kb,  _  = self._has_keyboard(s)
        com, _  = self._is_common(s)
        if seq:  penalty *= 0.02
        if rep:  penalty *= 0.05
        if kb:   penalty *= 0.03
        if com:  penalty *= 0.000001
        sh = self._shannon_entropy(s)
        if sh < 30: penalty *= 0.1
        if sh < 20: penalty *= 0.1
        return max(base * penalty, 1.0)

    # ── main assessment ───────────────────────────────────────────────────────
    def assess(self, password: str) -> tuple:
        if not isinstance(password, str):
            return "WEAK", [], {"error": "Not a string"}
        s = password

        if not s:
            return "WEAK", [{"criterion": "Input", "ok": False,
                             "details": "Empty password"}], {}

        checks = []
        notes  = []
        meta   = {}

        # Basic checks
        len_ok    = len(s) >= self.min_length
        upper_ok  = bool(re.search(r"[A-Z]", s))
        lower_ok  = bool(re.search(r"[a-z]", s))
        digit_ok  = bool(re.search(r"\d",    s))
        symbol_ok = bool(re.search(r"[\W_]", s))
        space_ok  = " " not in s

        seq,  seq_ex  = self._is_sequential(s)
        rep,  rep_ex  = self._has_repeats(s)
        kb,   kb_ex   = self._has_keyboard(s)
        common, com_r = self._is_common(s)
        pos_weak      = self._positional_weakness(s)
        dist          = self._char_distribution(s)
        sh            = self._shannon_entropy(s)
        cs            = self._charset_size(s)

        checks += [
            {"criterion": f"Length  ≥ {self.min_length}",
             "ok": len_ok,    "details": f"{len(s)} characters"},
            {"criterion": "Uppercase  [A-Z]",
             "ok": upper_ok,  "details": f"Found ({dist['upper']} chars)" if upper_ok  else "Missing"},
            {"criterion": "Lowercase  [a-z]",
             "ok": lower_ok,  "details": f"Found ({dist['lower']} chars)" if lower_ok  else "Missing"},
            {"criterion": "Digit  [0-9]",
             "ok": digit_ok,  "details": f"Found ({dist['digit']} chars)" if digit_ok  else "Missing"},
            {"criterion": "Special character",
             "ok": symbol_ok, "details": f"Found ({dist['symbol']} chars)" if symbol_ok else "Missing"},
            {"criterion": "No spaces",
             "ok": space_ok,  "details": "Clean" if space_ok else f"{dist['space']} space(s) detected"},
            {"criterion": "Unique characters",
             "ok": dist["unique"] >= max(8, len(s)//2),
             "details": f"{dist['unique']} of {len(s)} are unique"},
            {"criterion": "Sequential pattern",
             "ok": not seq,   "details": f"Detected: '{seq_ex}'" if seq else "None detected"},
            {"criterion": "Repetition pattern",
             "ok": not rep,   "details": f"Detected: '{rep_ex}'" if rep else "None detected"},
            {"criterion": "Keyboard pattern",
             "ok": not kb,    "details": f"Detected: '{kb_ex}'" if kb  else "None detected"},
            {"criterion": "Common password",
             "ok": not common,"details": f"Risk — {com_r}" if common else "Not in wordlist"},
            {"criterion": "Entropy ≥ 45 bits",
             "ok": sh >= 45,  "details": f"{sh:.1f} bits  ({_entropy_grade(sh)})"},
            {"criterion": "Charset diversity",
             "ok": cs >= 52,  "details": f"Pool size: {cs} characters"},
        ]

        if pos_weak:
            for pw_issue in pos_weak:
                checks.append({
                    "criterion": "Positional weakness",
                    "ok": False,
                    "details": pw_issue
                })

        # Crack time estimates
        guesses            = self._estimate_guesses(s)
        meta["guesses"]    = guesses
        meta["entropy_bits"]   = sh
        meta["charset_size"]   = cs
        meta["distribution"]   = dist
        meta["online_time"]    = _human_time(guesses / self.ONLINE_RATE)
        meta["offline_time"]   = _human_time(guesses / self.OFFLINE_RATE)
        meta["cluster_time"]   = _human_time(guesses / self.CLUSTER_RATE)
        meta["entropy_grade"]  = _entropy_grade(sh)

        # Scoring
        fails = sum(1 for c in checks if not c["ok"])
        if common or (kb and seq) or (len(s) < 6):
            level = "CRITICAL"
        elif common or kb or seq or (len(s) < 10 and sh < 35):
            level = "WEAK"
        elif sh >= 60 and fails <= 2:
            level = "STRONG"
        elif sh >= 45 and fails <= 4:
            level = "MEDIUM"
        else:
            level = "WEAK"

        # Recommendations
        if not len_ok:
            notes.append(f"Increase length to at least {self.min_length} characters.")
        if not (upper_ok and lower_ok and digit_ok and symbol_ok):
            missing = []
            if not upper_ok: missing.append("uppercase")
            if not lower_ok: missing.append("lowercase")
            if not digit_ok: missing.append("digits")
            if not symbol_ok: missing.append("special symbols")
            notes.append(f"Add: {', '.join(missing)}.")
        if rep:   notes.append(f"Avoid repeated characters (e.g. '{rep_ex}').")
        if seq:   notes.append(f"Avoid sequential patterns (e.g. '{seq_ex}').")
        if kb:    notes.append(f"Avoid keyboard patterns (e.g. '{kb_ex}').")
        if common:notes.append(f"Password is in common wordlists ({com_r}). Change it.")
        if pos_weak:
            for pw_issue in pos_weak:
                notes.append(f"Positional weakness: {pw_issue}.")
        if dist["unique"] < 5:
            notes.append("Use more unique characters.")
        if not notes:
            notes.append("Excellent! Your password meets all criteria.")

        meta["notes"]  = notes
        meta["fails"]  = fails
        meta["level"]  = level
        return level, checks, meta
