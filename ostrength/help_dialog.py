

from .deps import scrolledtext, tk
from .constants import APP_NAME, BG, BLUE, BORDER, CYAN, DEV, DIM, FONT, GREEN, ORANGE, RED, SB, SB2, SITE, VERSION, WHITE, YEAR, YELLOW

# ═══════════════════════════════════════════════════════════════════════════════
#  HELP DIALOG
# ═══════════════════════════════════════════════════════════════════════════════

class HelpDialog(tk.Toplevel):
    """Rich tabbed help dialog."""

    SECTIONS = {
        "Quick Start": [
            (CYAN,   "━━  QUICK START  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"),
            (WHITE,  "1.  Type your password in the input field (left panel)."),
            (WHITE,  "2.  Watch the live strength meter update as you type."),
            (WHITE,  "3.  Press  ▶ ANALYZE  or hit  Enter  for a full report."),
            (WHITE,  "4.  Click  👁  to reveal or hide the password."),
            (WHITE,  "5.  Adjust the minimum length slider under SETTINGS."),
            (WHITE,  "6.  Use  💡 GENERATE  to create a secure random password."),
            (WHITE,  "7.  Click  📋 BATCH  to analyze multiple passwords at once."),
            (WHITE,  "8.  Click  💾 EXPORT  to save the report in your format."),
            ("",     ""),
            (YELLOW, "  Keyboard Shortcuts:"),
            (DIM,    "  Enter          →  Run analysis"),
            (DIM,    "  Ctrl+R         →  Reset form"),
            (DIM,    "  Ctrl+G         →  Generate password"),
            (DIM,    "  Ctrl+E         →  Export results"),
            (DIM,    "  Ctrl+B         →  Batch mode"),
            (DIM,    "  Ctrl+H / F1    →  This help"),
            (DIM,    "  Ctrl+Q         →  Quit"),
        ],
        "Analysis": [
            (CYAN,   "━━  WHAT IS ANALYZED  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"),
            ("",     ""),
            (YELLOW, "  ▸  Length"),
            (DIM,    "     Configurable minimum (8–32). Longer = harder to crack."),
            ("",     ""),
            (YELLOW, "  ▸  Character Classes"),
            (DIM,    "     Uppercase [A-Z] · Lowercase [a-z] · Digits [0-9]"),
            (DIM,    "     Special characters [!@#$…] · All four = wider charset."),
            ("",     ""),
            (YELLOW, "  ▸  Sequential Patterns"),
            (DIM,    "     '1234', 'abcd', 'wxyz', reverse sequences detected."),
            ("",     ""),
            (YELLOW, "  ▸  Repetition Patterns"),
            (DIM,    "     'aaaa', 'ababab', long repeated chunks penalized."),
            ("",     ""),
            (YELLOW, "  ▸  Keyboard Walk Patterns"),
            (DIM,    "     'qwerty', 'asdf', '1qaz', '2wsx' and 20+ variants."),
            ("",     ""),
            (YELLOW, "  ▸  Common Password Wordlist"),
            (DIM,    "     500+ most common passwords + leet-speak normalization."),
            (DIM,    "     'p@$$w0rd' and 'password' are treated the same."),
            ("",     ""),
            (YELLOW, "  ▸  Shannon Entropy"),
            (DIM,    "     Information-theoretic measure of unpredictability."),
            (DIM,    "     Target: ≥ 45 bits (MEDIUM), ≥ 60 bits (STRONG)."),
            ("",     ""),
            (YELLOW, "  ▸  Positional Weakness"),
            (DIM,    "     Digits only at edges, trailing !, simple Title Case."),
            ("",     ""),
            (YELLOW, "  ▸  Character Distribution"),
            (DIM,    "     Count of each class + unique character ratio."),
        ],
        "Strength Levels": [
            (CYAN,   "━━  STRENGTH LEVELS  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"),
            ("",     ""),
            (RED,    "  ◉  CRITICAL"),
            (DIM,    "     Common password OR keyboard walk AND sequential."),
            (DIM,    "     Change this password immediately."),
            ("",     ""),
            (RED,    "  ○  WEAK"),
            (DIM,    "     Common/keyboard/sequential OR low entropy (<35 bits)."),
            (DIM,    "     Susceptible to dictionary and brute-force attacks."),
            ("",     ""),
            (YELLOW, "  ◑  MEDIUM"),
            (DIM,    "     Entropy ≥ 45 bits AND ≤ 4 criteria failed."),
            (DIM,    "     Acceptable for low-risk accounts; improve if possible."),
            ("",     ""),
            (GREEN,  "  ●  STRONG"),
            (DIM,    "     Entropy ≥ 60 bits AND ≤ 2 criteria failed."),
            (DIM,    "     Suitable for high-value accounts."),
        ],
        "Crack Time": [
            (CYAN,   "━━  CRACK TIME ESTIMATES  ━━━━━━━━━━━━━━━━━━━━━━━━━━━"),
            ("",     ""),
            (YELLOW, "  Three attack scenarios are simulated:"),
            ("",     ""),
            (BLUE,   "  ① Online Attack  (100 guesses/sec)"),
            (DIM,    "     Rate-limited login form (no lockout)."),
            (DIM,    "     Realistic for web services without account lockout."),
            ("",     ""),
            (BLUE,   "  ② Offline GPU  (10 Billion/sec)"),
            (DIM,    "     Stolen hash cracked with a modern GPU."),
            (DIM,    "     Assumes bcrypt/scrypt-equivalent hardening."),
            ("",     ""),
            (BLUE,   "  ③ GPU Cluster  (10 Trillion/sec)"),
            (DIM,    "     Organized attack on MD5/NTLM hashes."),
            (DIM,    "     Realistic for leaked database scenarios."),
            ("",     ""),
            (ORANGE, "  Note: Times are theoretical estimates. Real-world"),
            (ORANGE, "  cracking depends on hash algorithm, salt, hardware,"),
            (ORANGE, "  and wordlist coverage. Use them as relative indicators."),
        ],
        "Export": [
            (CYAN,   "━━  EXPORT OPTIONS  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"),
            ("",     ""),
            (YELLOW, "  After analysis, click  💾 EXPORT  to save results."),
            (WHITE,  "  You will be prompted to choose your format:"),
            ("",     ""),
            (GREEN,  "  ▸  TXT  —  Plain-text report. Human-readable."),
            (GREEN,  "  ▸  JSON —  Machine-readable. Ideal for scripting."),
            (GREEN,  "  ▸  CSV  —  Spreadsheet-compatible. Open in Excel."),
            (GREEN,  "  ▸  HTML —  Styled report. Open in any browser."),
            ("",     ""),
            (DIM,    "  The password itself is always stored masked (***)."),
            (DIM,    "  Saved files are named with a timestamp automatically."),
        ],
        "Legal": [
            (CYAN,   "━━  LEGAL & ETHICAL USE  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━"),
            ("",     ""),
            (ORANGE, "  ⚠  USE ONLY ON PASSWORDS YOU OWN OR ARE"),
            (ORANGE, "     EXPLICITLY AUTHORIZED TO TEST."),
            ("",     ""),
            (DIM,    "  This tool is intended for:"),
            (WHITE,  "  •  Personal password hygiene assessment"),
            (WHITE,  "  •  Security awareness training"),
            (WHITE,  "  •  Authorized penetration testing"),
            (WHITE,  "  •  Educational purposes"),
            ("",     ""),
            (DIM,    "  Unauthorized use to test credentials of others"),
            (DIM,    "  may be illegal in your jurisdiction."),
            ("",     ""),
            (DIM,    f"  {APP_NAME} {VERSION}  —  Developed by {DEV}"),
            (DIM,    f"  {SITE}  —  © {YEAR}  —  GPL-3.0 License"),
        ],
    }

    def __init__(self, parent):
        super().__init__(parent)
        self.title(f"Help & Documentation — {APP_NAME} {VERSION}")
        self.geometry("720x560")
        self.configure(bg=BG)
        self.transient(parent)
        self.grab_set()
        self.resizable(True, True)
        self.minsize(600, 400)
        self._center()
        self._build()
        self.bind("<Escape>", lambda e: self.destroy())

    def _center(self):
        self.update_idletasks()
        pw = self.master.winfo_x() + self.master.winfo_width()  // 2
        ph = self.master.winfo_y() + self.master.winfo_height() // 2
        self.geometry(f"+{pw - 360}+{ph - 280}")

    def _build(self):
        # Title bar
        hdr = tk.Frame(self, bg=SB, height=56)
        hdr.pack(fill="x"); hdr.pack_propagate(False)
        tk.Label(hdr, text=f"🦉  {APP_NAME} — Help & Documentation",
                 fg=CYAN, bg=SB, font=(FONT, 13, "bold")).pack(
                 side="left", padx=16, pady=12)
        tk.Label(hdr, text=VERSION, fg=DIM, bg=SB,
                 font=(FONT, 9)).pack(side="left")
        tk.Button(hdr, text=" ✕ ", fg=DIM, bg=SB, relief=tk.FLAT,
                  font=(FONT, 10), cursor="hand2",
                  activebackground=RED, activeforeground=WHITE,
                  command=self.destroy).pack(side="right", padx=8)
        tk.Frame(self, bg=BORDER, height=1).pack(fill="x")

        # Tab strip + content
        body = tk.Frame(self, bg=BG)
        body.pack(expand=True, fill="both")

        self._tab_btns = {}
        tab_bar = tk.Frame(body, bg=SB2, width=140)
        tab_bar.pack(side="left", fill="y")
        tab_bar.pack_propagate(False)

        self._content = scrolledtext.ScrolledText(
            body, bg=BG, fg=WHITE,
            font=(FONT, 9), borderwidth=0, relief=tk.FLAT,
            padx=20, pady=16, state=tk.DISABLED,
            wrap=tk.WORD)
        self._content.pack(side="left", expand=True, fill="both")

        for section in self.SECTIONS:
            b = tk.Button(
                tab_bar, text=section,
                bg=SB2, fg=DIM,
                relief=tk.FLAT, anchor="w",
                font=(FONT, 9),
                cursor="hand2",
                padx=14, pady=8,
                activebackground=BG,
                activeforeground=CYAN,
                command=lambda s=section: self._show_section(s))
            b.pack(fill="x")
            self._tab_btns[section] = b

        # Close button
        tk.Frame(self, bg=BORDER, height=1).pack(fill="x")
        tk.Button(self, text="  Close  [Esc]",
                  fg=BG, bg=CYAN, relief=tk.FLAT, cursor="hand2",
                  font=(FONT, 9, "bold"),
                  command=self.destroy).pack(pady=10)

        # Show first section
        first = next(iter(self.SECTIONS))
        self._show_section(first)

    def _show_section(self, section: str):
        # Highlight active tab
        for s, b in self._tab_btns.items():
            b.config(bg=BG if s == section else SB2,
                     fg=CYAN if s == section else DIM,
                     font=(FONT, 9, "bold" if s == section else "normal"))

        self._content.config(state=tk.NORMAL)
        self._content.delete("1.0", tk.END)

        for i, (colour, text) in enumerate(self.SECTIONS[section]):
            if not colour:
                self._content.insert(tk.END, "\n")
                continue
            tag = f"tag_{i}"
            start = self._content.index("end-1c")
            self._content.insert(tk.END, f"  {text}\n")
            self._content.tag_add(tag, start, self._content.index("end-1c"))
            bold = colour in (CYAN, YELLOW)
            self._content.tag_configure(
                tag, foreground=colour,
                font=(FONT, 9, "bold") if bold else (FONT, 9))

        self._content.config(state=tk.DISABLED)
        self._content.see("1.0")
