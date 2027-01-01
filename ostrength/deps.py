

#!/usr/bin/env python3
# ╔══════════════════════════════════════════════════════════════════════════╗
# ║                                                                          ║
# ║   ██████╗ ███████╗████████╗██████╗ ███████╗███╗   ██╗ ██████╗ ████████╗ ║
# ║  ██╔═══██╗██╔════╝╚══██╔══╝██╔══██╗██╔════╝████╗  ██║██╔════╝╚══██╔══╝ ║
# ║  ██║   ██║███████╗   ██║   ██████╔╝█████╗  ██╔██╗ ██║██║  ███╗  ██║    ║
# ║  ██║   ██║╚════██║   ██║   ██╔══██╗██╔══╝  ██║╚██╗██║██║   ██║  ██║    ║
# ║  ╚██████╔╝███████║   ██║   ██║  ██║███████╗██║ ╚████║╚██████╔╝  ██║    ║
# ║   ╚═════╝ ╚══════╝   ╚═╝   ╚═╝  ╚═╝╚══════╝╚═╝  ╚═══╝ ╚═════╝   ╚═╝   ║
# ║                                                                          ║
# ║   Tool      : OStrength — Professional Password Strength Analyzer       ║
# ║   Category  : OSecurity / Credential Analysis                           ║
# ║   Developer : khaled.s.haddad                                           ║
# ║   Website   : owlsec.org                                                ║
# ║   Version   : v2.0.0                                                    ║
# ║   Year      : 2026                                                      ║
# ║   License   : GPL-3.0                                                   ║
# ║                                                                         ║
# ║   Features  :                                                           ║
# ║     ► Shannon entropy + charset-size analysis                           ║
# ║     ► Sequential / repeat / keyboard pattern detection                  ║
# ║     ► Leetspeak normalization                                           ║
# ║     ► Extended common-password wordlist (500+)                          ║
# ║     ► Crack-time estimate (online & offline GPU)                        ║
# ║     ► Live strength meter + colour-coded result table                   ║
# ║     ► Show / hide password toggle                                       ║
# ║     ► Export results (TXT / JSON / CSV / HTML) — user choice           ║
# ║     ► Password history (current session)                                ║
# ║     ► Password generator with customizable options                      ║
# ║     ► Batch analysis (multi-line paste mode)                            ║
# ║     ► Configurable minimum length (8-32 chars)                          ║
# ║     ► Full keyboard shortcut support                                    ║
# ║     ► Animated splash screen                                            ║
# ║     ► Professional help dialog with sections                            ║
# ║                                                                         ║
# ║   Requires  : tkinter (stdlib), secrets (stdlib)                        ║
# ╚═════════════════════════════════════════════════════════════════════════╝

import argparse
import re
import math
import platform
import json
import csv
import secrets
import string
import datetime
import os
import io
from pathlib import Path
from collections import Counter
try:
    import tkinter as tk
    from tkinter import ttk, scrolledtext, messagebox, filedialog
except ImportError:
    tk = None
    ttk = None
    scrolledtext = None
    messagebox = None
    filedialog = None
