

from .deps import tk
from .constants import APP_NAME, BG, BORDER, BTN_BG, CYAN, DIM, ENTRY_BG, FONT, GREEN, HOVER_BG, SB, WHITE, YELLOW
from .utils import generate_password

# ═══════════════════════════════════════════════════════════════════════════════
#  GENERATOR DIALOG
# ═══════════════════════════════════════════════════════════════════════════════

class GeneratorDialog(tk.Toplevel):
    """Cryptographically-secure password generator dialog."""

    def __init__(self, parent, on_use_callback):
        super().__init__(parent)
        self.title(f"Password Generator — {APP_NAME}")
        self.geometry("480x380")
        self.configure(bg=BG)
        self.transient(parent)
        self.grab_set()
        self.resizable(False, False)
        self.on_use = on_use_callback
        self._center()
        self._build()
        self.bind("<Escape>", lambda e: self.destroy())
        self._generate()

    def _center(self):
        self.update_idletasks()
        px = self.master.winfo_x() + self.master.winfo_width()  // 2
        py = self.master.winfo_y() + self.master.winfo_height() // 2
        self.geometry(f"+{px - 240}+{py - 190}")

    def _build(self):
        hdr = tk.Frame(self, bg=SB, height=48)
        hdr.pack(fill="x"); hdr.pack_propagate(False)
        tk.Label(hdr, text="💡  Password Generator",
                 fg=CYAN, bg=SB, font=(FONT, 12, "bold")).pack(
                 side="left", padx=16, pady=10)
        tk.Frame(self, bg=BORDER, height=1).pack(fill="x")

        body = tk.Frame(self, bg=BG, padx=24, pady=16)
        body.pack(expand=True, fill="both")

        # Options
        self.use_upper   = tk.BooleanVar(value=True)
        self.use_lower   = tk.BooleanVar(value=True)
        self.use_digits  = tk.BooleanVar(value=True)
        self.use_symbols = tk.BooleanVar(value=True)
        self.use_noamb   = tk.BooleanVar(value=True)
        self.length_var  = tk.IntVar(value=20)

        def opt(text, var):
            f = tk.Frame(body, bg=BG)
            f.pack(fill="x", pady=2)
            tk.Checkbutton(f, text=text, variable=var,
                           bg=BG, fg=WHITE, selectcolor=BG,
                           activebackground=BG, activeforeground=CYAN,
                           font=(FONT, 9)).pack(side="left")

        tk.Label(body, text="+-- OPTIONS",
                 fg=YELLOW, bg=BG, font=(FONT, 8, "bold"),
                 anchor="w").pack(fill="x", pady=(0, 4))

        opt("Uppercase [A-Z]",        self.use_upper)
        opt("Lowercase [a-z]",        self.use_lower)
        opt("Digits [0-9]",           self.use_digits)
        opt("Special characters [!@#…]", self.use_symbols)
        opt("Exclude ambiguous chars (0,O,1,l,I)", self.use_noamb)

        tk.Frame(body, bg=BORDER, height=1).pack(fill="x", pady=10)

        # Length slider
        row = tk.Frame(body, bg=BG)
        row.pack(fill="x", pady=(0, 10))
        tk.Label(row, text="+-- LENGTH",
                 fg=YELLOW, bg=BG, font=(FONT, 8, "bold")).pack(side="left")
        self.len_disp = tk.Label(row, text="20",
                                  fg=CYAN, bg=BG, font=(FONT, 9, "bold"), width=4)
        self.len_disp.pack(side="right")
        scale = tk.Scale(body, from_=8, to=64, orient="horizontal",
                         variable=self.length_var, bg=BG, fg=CYAN,
                         highlightthickness=0, troughcolor=BORDER,
                         command=lambda v: self.len_disp.config(text=str(int(float(v)))))
        scale.pack(fill="x")

        # Generated password display
        tk.Frame(body, bg=BORDER, height=1).pack(fill="x", pady=(10, 6))
        self.gen_var = tk.StringVar()
        gen_entry = tk.Entry(body, textvariable=self.gen_var,
                             bg=ENTRY_BG, fg=GREEN,
                             insertbackground=CYAN,
                             font=(FONT, 12, "bold"),
                             relief=tk.FLAT,
                             highlightthickness=1,
                             highlightcolor=CYAN,
                             highlightbackground=BORDER,
                             state="readonly",
                             readonlybackground=ENTRY_BG)
        gen_entry.pack(fill="x", ipady=8)

        # Buttons
        btn_row = tk.Frame(body, bg=BG)
        btn_row.pack(fill="x", pady=(12, 0))

        def mkbtn(parent, text, cmd, fg=WHITE, bg=BTN_BG, bold=False):
            tk.Button(parent, text=text, command=cmd,
                      fg=fg, bg=bg, relief=tk.FLAT, cursor="hand2",
                      font=(FONT, 9, "bold" if bold else "normal"),
                      highlightthickness=1, highlightbackground=BORDER,
                      activebackground=HOVER_BG).pack(
                      side="left", expand=True, fill="x", padx=4, ipady=5)

        mkbtn(btn_row, "🔄  Regenerate", self._generate)
        mkbtn(btn_row, "✔  Use This Password", self._use,
              fg=BG, bg=CYAN, bold=True)
        mkbtn(btn_row, "  Cancel  ", self.destroy, fg=DIM)

    def _generate(self):
        pwd = generate_password(
            length=self.length_var.get(),
            use_upper=self.use_upper.get(),
            use_lower=self.use_lower.get(),
            use_digits=self.use_digits.get(),
            use_symbols=self.use_symbols.get(),
            exclude_ambiguous=self.use_noamb.get()
        )
        self.gen_var.set(pwd)

    def _use(self):
        self.on_use(self.gen_var.get())
        self.destroy()
