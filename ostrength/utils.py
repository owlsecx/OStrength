

from .deps import secrets, string

# ═══════════════════════════════════════════════════════════════════════════════
#  UTILITY FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════════

def _human_time(seconds: float) -> str:
    """Convert seconds to human-readable crack time."""
    if seconds < 0.001:   return "Instantly"
    if seconds < 1:       return f"{seconds*1000:.0f} milliseconds"
    m  = 60;   h  = 3600;   d  = 86400
    w  = 604800; mo = 2_592_000; y = 31_536_000
    if seconds < m:       return f"{int(seconds)} seconds"
    if seconds < h:       return f"{int(seconds // m)} minutes {int((seconds % m))} sec"
    if seconds < d:       return f"{int(seconds // h)} hours"
    if seconds < w:       return f"{int(seconds // d)} days"
    if seconds < mo:      return f"{int(seconds // w)} weeks"
    if seconds < y:       return f"{int(seconds // mo)} months"
    v = seconds / y
    if v < 1_000:         return f"{v:.1f} years"
    if v < 1_000_000:     return f"{v/1e3:.1f}K years"
    if v < 1_000_000_000: return f"{v/1e6:.1f}M years"
    if v < 1e12:          return f"{v/1e9:.1f}B years"
    return f"Heat death of the universe+ 🌌"


def _entropy_grade(bits: float) -> str:
    if bits >= 100: return "Excellent"
    if bits >= 75:  return "Very Good"
    if bits >= 60:  return "Good"
    if bits >= 45:  return "Fair"
    if bits >= 30:  return "Poor"
    return "Very Poor"


def generate_password(length: int = 16,
                      use_upper: bool = True,
                      use_lower: bool = True,
                      use_digits: bool = True,
                      use_symbols: bool = True,
                      exclude_ambiguous: bool = True) -> str:
    """Cryptographically secure password generator."""
    pool = ""
    required = []

    ambiguous = "0O1lI|`"

    if use_lower:
        chars = string.ascii_lowercase
        if exclude_ambiguous:
            chars = "".join(c for c in chars if c not in ambiguous)
        pool += chars
        required.append(secrets.choice(chars))

    if use_upper:
        chars = string.ascii_uppercase
        if exclude_ambiguous:
            chars = "".join(c for c in chars if c not in ambiguous)
        pool += chars
        required.append(secrets.choice(chars))

    if use_digits:
        chars = string.digits
        if exclude_ambiguous:
            chars = "".join(c for c in chars if c not in ambiguous)
        pool += chars
        required.append(secrets.choice(chars))

    if use_symbols:
        chars = "!@#$%^&*()-_=+[]{}|;:,.<>?"
        pool += chars
        required.append(secrets.choice(chars))

    if not pool:
        pool = string.ascii_letters + string.digits
        required = [secrets.choice(pool)]

    length = max(length, len(required))
    rest   = [secrets.choice(pool) for _ in range(length - len(required))]
    pwd    = required + rest
    secrets.SystemRandom().shuffle(pwd)
    return "".join(pwd)
