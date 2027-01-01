from __future__ import annotations


from .deps import datetime, messagebox, platform, scrolledtext, tk, ttk
from .batch_dialog import BatchDialog
from .constants import APP_NAME, BG, BORDER, BTN_BG, CYAN, DEV, DIM, DIM2, ENTRY_BG, FONT, FONT_MONO, GREEN, HOVER_BG, LEVEL_COLOUR, MAGENTA, ORANGE, PURPLE, RED, SB, SB2, SCORE_VALUE, SITE, STB, TAGLINE, VERSION, WHITE, YEAR, YELLOW
from .engine import PasswordStrengthChecker
from .export_dialog import ExportDialog
from .generator_dialog import GeneratorDialog
from .help_dialog import HelpDialog
from .splash import SplashScreen

# ═══════════════════════════════════════════════════════════════════════════════
#  MAIN APPLICATION
# ═══════════════════════════════════════════════════════════════════════════════

class OStrengthApp(tk.Tk):

    def __init__(self):
        super().__init__()
        self.withdraw()   # hide main window until splash done

        self.title(f"🦉  {APP_NAME}  {VERSION}  —  {SITE}")
        self.configure(bg=BG)

        if platform.system() != "Windows":
            try: self.attributes("-zoomed", True)
            except Exception: self.state("normal")
        else:
            self.state("zoomed")

        self.minsize(1100, 640)
        self.protocol("WM_DELETE_WINDOW", self._safe_exit)

        self.checker      = PasswordStrengthChecker(min_length=12)
        self._show_pw     = False
        self._last_level  = None
        self._last_checks = []
        self._last_meta   = {}
        self._history     = []   # session history

        self._build_style()
        self._build_ui()
        self._bind_shortcuts()

        # Show splash, then reveal app
        splash = SplashScreen(self)
        self.wait_window(splash)
        self.deiconify()
        self.pw_entry.focus_set()

    # ── Style ─────────────────────────────────────────────────────────────────
    def _build_style(self):
        s = ttk.Style()
        try:   s.theme_use("clam")
        except Exception: pass

        s.configure("Treeview",
                    background=BG, foreground=WHITE,
                    fieldbackground=BG, rowheight=26,
                    borderwidth=0, font=(FONT, 9))
        s.configure("Treeview.Heading",
                    background=SB, foreground=CYAN,
                    font=(FONT, 9, "bold"), relief="flat")
        s.map("Treeview",
              background=[("selected", "#1f2f3e")],
              foreground=[("selected", WHITE)])

        s.configure("Strength.Horizontal.TProgressbar",
                    troughcolor=BORDER, bordercolor=BORDER,
                    background=GREEN, lightcolor=GREEN, darkcolor=GREEN,
                    thickness=12)

        s.configure("Scrollbar.Vertical.TScrollbar",
                    background=BTN_BG, troughcolor=BG,
                    bordercolor=BORDER, arrowcolor=DIM)

    # ── UI ────────────────────────────────────────────────────────────────────
    def _build_ui(self):
        self._build_header()
        self._build_paned()
        self._build_statusbar()

    # ── Header ────────────────────────────────────────────────────────────────
    def _build_header(self):
        hdr = tk.Frame(self, bg=SB, height=52)
        hdr.pack(fill="x"); hdr.pack_propagate(False)

        # Logo
        tk.Label(hdr, text="  🦉  ", fg=CYAN, bg=SB,
                 font=(FONT, 16, "bold")).pack(side="left")
        tk.Label(hdr, text=APP_NAME, fg=CYAN, bg=SB,
                 font=(FONT, 14, "bold")).pack(side="left")
        tk.Label(hdr, text=f" {VERSION}", fg=DIM, bg=SB,
                 font=(FONT, 9)).pack(side="left")
        tk.Label(hdr, text="  │  ", fg=BORDER, bg=SB,
                 font=(FONT, 12)).pack(side="left")
        tk.Label(hdr, text=TAGLINE, fg=MAGENTA, bg=SB,
                 font=(FONT, 9)).pack(side="left")

        # Header buttons
        def hbtn(text, cmd, fg=CYAN, bg=SB):
            b = tk.Button(hdr, text=text, command=cmd,
                          fg=fg, bg=bg, relief=tk.FLAT,
                          highlightthickness=1, highlightbackground=BORDER,
                          activebackground=BORDER, activeforeground=CYAN,
                          font=(FONT, 8, "bold"), cursor="hand2",
                          padx=8, pady=4)
            b.pack(side="right", padx=6, pady=8)
            return b

        hbtn("  ✕  EXIT  ",    self._safe_exit,    fg=DIM)
        hbtn("  ?  HELP  ",    self._show_help)
        hbtn("  📋  BATCH  ",  self._show_batch)
        hbtn("  💡  GENERATE ",self._show_generator)

        tk.Frame(self, bg=BORDER, height=1).pack(fill="x")

    # ── Paned layout ──────────────────────────────────────────────────────────
    def _build_paned(self):
        paned = tk.PanedWindow(self, orient=tk.HORIZONTAL,
                               bg=BG, sashwidth=4, sashrelief=tk.FLAT,
                               sashpad=0)
        paned.pack(expand=True, fill="both")
        left  = self._build_left(paned)
        right = self._build_right(paned)
        paned.add(left,  minsize=300)
        paned.add(right, minsize=650)
        paned.sash_place(0, 340, 0)

    # ── Left Panel ────────────────────────────────────────────────────────────
    def _build_left(self, parent) -> tk.Frame:
        left = tk.Frame(parent, bg=SB)

        def section(title, pady_top=12):
            tk.Frame(left, bg=BORDER, height=1).pack(
                fill="x", padx=8, pady=(pady_top, 0))
            tk.Label(left, text=f"  ┌── {title}",
                     fg=YELLOW, bg=SB,
                     font=(FONT, 8, "bold"), anchor="w").pack(fill="x")

        def lbl(text, colour=DIM):
            tk.Label(left, text=f"  {text}",
                     fg=colour, bg=SB,
                     font=(FONT, 8), anchor="w").pack(fill="x", pady=(4, 1))

        def btn(text, cmd, fg_c=WHITE, bg_c=BTN_BG, bold=False):
            b = tk.Button(left, text=text, command=cmd,
                          fg=fg_c, bg=bg_c, relief=tk.FLAT, cursor="hand2",
                          highlightthickness=1, highlightbackground=BORDER,
                          activebackground=HOVER_BG, activeforeground=fg_c,
                          font=(FONT, 9, "bold" if bold else "normal"))
            b.pack(fill="x", padx=10, pady=3, ipady=6)
            return b

        # ── INPUT ─────────────────────────────────────────────────────────────
        section("PASSWORD INPUT", pady_top=10)
        lbl("Enter password to analyze:")

        row = tk.Frame(left, bg=SB)
        row.pack(fill="x", padx=10, pady=(2, 0))

        self.pw_var = tk.StringVar()
        self.pw_entry = tk.Entry(
            row, textvariable=self.pw_var, show="•",
            bg=ENTRY_BG, fg=WHITE, insertbackground=CYAN,
            selectbackground=CYAN, selectforeground=BG,
            highlightthickness=1, highlightcolor=CYAN,
            highlightbackground=BORDER, relief=tk.FLAT,
            font=(FONT, 12))
        self.pw_entry.pack(side="left", fill="x", expand=True, ipady=7)
        self.pw_entry.bind("<Return>", lambda e: self._analyze())

        self.eye_btn = tk.Button(
            row, text=" 👁 ", command=self._toggle_show,
            fg=DIM, bg=ENTRY_BG, relief=tk.FLAT,
            highlightthickness=0, cursor="hand2",
            font=(FONT, 10), activebackground=ENTRY_BG)
        self.eye_btn.pack(side="left", padx=(2, 0))

        # Character counter
        self.char_count_lbl = tk.Label(
            left, text="  0 characters",
            fg=DIM2, bg=SB, font=(FONT, 7), anchor="w")
        self.char_count_lbl.pack(fill="x", padx=10, pady=(2, 0))

        # ── Live strength meter ────────────────────────────────────────────────
        lbl("Live strength indicator:")
        self.meter_var = tk.DoubleVar(value=0)
        self.meter = ttk.Progressbar(
            left, variable=self.meter_var,
            maximum=100, mode="determinate",
            style="Strength.Horizontal.TProgressbar")
        self.meter.pack(fill="x", padx=10, pady=(2, 0))

        self.meter_lbl = tk.Label(left, text="",
                                   fg=DIM, bg=SB,
                                   font=(FONT, 8, "bold"), anchor="w")
        self.meter_lbl.pack(fill="x", padx=12, pady=(2, 4))

        self.pw_var.trace_add("write", self._live_update)

        # ── ACTIONS ───────────────────────────────────────────────────────────
        section("ACTIONS")
        btn("  ▶  ANALYZE STRENGTH  [Enter]",
            self._analyze, fg_c=BG, bg_c=CYAN, bold=True)
        btn("  💾  EXPORT RESULTS  [Ctrl+E]", self._export_results)
        btn("  ✕  RESET FORM  [Ctrl+R]",      self._reset)

        # ── SETTINGS ──────────────────────────────────────────────────────────
        section("SETTINGS")
        lbl("Minimum password length:")
        row2 = tk.Frame(left, bg=SB)
        row2.pack(fill="x", padx=10, pady=(2, 0))
        self.minlen_var = tk.IntVar(value=12)
        self.minlen_scale = tk.Scale(
            row2, from_=8, to=32, orient="horizontal",
            variable=self.minlen_var,
            bg=SB, fg=CYAN, highlightthickness=0,
            troughcolor=BORDER,
            command=lambda v: (
                setattr(self.checker, "min_length", int(float(v))),
                self.minlen_lbl.config(text=str(int(float(v))))))
        self.minlen_scale.pack(fill="x", side="left", expand=True)
        self.minlen_lbl = tk.Label(row2, text="12",
                                    fg=CYAN, bg=SB,
                                    font=(FONT, 9, "bold"), width=3)
        self.minlen_lbl.pack(side="left")

        # ── SESSION HISTORY ───────────────────────────────────────────────────
        section("SESSION HISTORY")
        lbl("Recent analyses (this session):")

        hist_frame = tk.Frame(left, bg=SB)
        hist_frame.pack(fill="both", expand=True, padx=10, pady=(2, 6))

        self.hist_list = tk.Listbox(
            hist_frame, bg=ENTRY_BG, fg=WHITE,
            font=(FONT, 8), relief=tk.FLAT,
            highlightthickness=1, highlightbackground=BORDER,
            selectbackground=CYAN, selectforeground=BG,
            activestyle="none", cursor="hand2")
        self.hist_list.pack(side="left", fill="both", expand=True)
        self.hist_list.bind("<Double-Button-1>", self._history_load)

        hist_scroll = ttk.Scrollbar(hist_frame, command=self.hist_list.yview)
        hist_scroll.pack(side="left", fill="y")
        self.hist_list.config(yscrollcommand=hist_scroll.set)

        return left

    # ── Right Panel ───────────────────────────────────────────────────────────
    def _build_right(self, parent) -> tk.Frame:
        right = tk.Frame(parent, bg=BG)

        # ── Result badge ──────────────────────────────────────────────────────
        top_row = tk.Frame(right, bg=BG)
        top_row.pack(fill="x", padx=16, pady=(10, 4))

        self.level_var = tk.StringVar(value="")
        self.level_lbl = tk.Label(
            top_row, textvariable=self.level_var,
            fg=DIM, bg=BG, font=(FONT, 24, "bold"), anchor="w")
        self.level_lbl.pack(side="left")

        # Stats strip
        self.stat_frame = tk.Frame(top_row, bg=BG)
        self.stat_frame.pack(side="right")

        self._stat_labels = {}
        for key in ["Entropy", "Online", "Offline", "Cluster"]:
            f = tk.Frame(self.stat_frame, bg=SB2,
                         highlightthickness=1, highlightbackground=BORDER)
            f.pack(side="left", padx=4)
            tk.Label(f, text=key, fg=DIM2, bg=SB2,
                     font=(FONT, 7), padx=8).pack()
            lbl = tk.Label(f, text="—", fg=CYAN, bg=SB2,
                           font=(FONT, 8, "bold"), padx=8, pady=3)
            lbl.pack()
            self._stat_labels[key] = lbl

        # ── Criteria treeview ─────────────────────────────────────────────────
        tk.Label(right, text="  ┌── CRITERIA BREAKDOWN",
                 fg=YELLOW, bg=BG,
                 font=(FONT, 8, "bold"), anchor="w").pack(
                 fill="x", padx=6, pady=(4, 2))

        tree_frame = tk.Frame(right, bg=BG)
        tree_frame.pack(fill="x", padx=8)

        cols = ("Criterion", "Status", "Details")
        self.tree = ttk.Treeview(tree_frame, columns=cols,
                                  show="headings", height=10)
        for col, w in zip(cols, [260, 90, 280]):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w, anchor="w", minwidth=60)

        self.tree.tag_configure("pass", foreground=GREEN)
        self.tree.tag_configure("fail", foreground=RED)

        vsb_tree = ttk.Scrollbar(tree_frame, orient="vertical",
                                   command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb_tree.set)
        self.tree.pack(side="left", fill="x", expand=True)
        vsb_tree.pack(side="left", fill="y")

        # ── Details log ───────────────────────────────────────────────────────
        tk.Label(right, text="  ┌── DETAILED ANALYSIS REPORT",
                 fg=YELLOW, bg=BG,
                 font=(FONT, 8, "bold"), anchor="w").pack(
                 fill="x", padx=6, pady=(10, 2))

        self.details = scrolledtext.ScrolledText(
            right, bg=BG, fg=WHITE,
            insertbackground=CYAN,
            font=(FONT_MONO, 9),
            borderwidth=0, relief=tk.FLAT,
            padx=14, pady=8,
            state=tk.NORMAL)
        self.details.pack(expand=True, fill="both", padx=8, pady=(0, 8))

        # Colour tags
        tag_cfg = {
            "hdr":  (CYAN,   True),
            "pass": (GREEN,  False),
            "fail": (RED,    False),
            "info": (DIM,    False),
            "rec":  (ORANGE, False),
            "sep":  (BORDER, False),
            "warn": (YELLOW, True),
            "bold": (WHITE,  True),
            "dist": (PURPLE, False),
        }
        for tag, (colour, bold) in tag_cfg.items():
            self.details.tag_configure(
                tag, foreground=colour,
                font=(FONT_MONO, 9, "bold") if bold else (FONT_MONO, 9))

        self._log("info", f"  {APP_NAME} {VERSION}  ·  {SITE}\n")
        self._log("info", f"  Developed by {DEV}  ·  © {YEAR}\n")
        self._log("sep",  "  " + "─" * 64 + "\n")
        self._log("info", "  Enter a password and press  ▶ ANALYZE STRENGTH\n")
        self._log("info", "  or press  Enter  to start.\n")

        return right

    # ── Status bar ────────────────────────────────────────────────────────────
    def _build_statusbar(self):
        tk.Frame(self, bg=BORDER, height=1).pack(fill="x")
        bar = tk.Frame(self, bg=STB)
        bar.pack(side="bottom", fill="x")

        self.status_lbl = tk.Label(
            bar, text=f"  {SITE}  │  {DEV}  │  {APP_NAME} {VERSION}  │  © {YEAR}",
            bg=STB, fg=DIM2, font=(FONT, 8), anchor="w")
        self.status_lbl.pack(side="left", fill="x", expand=True)

        self.time_lbl = tk.Label(
            bar, text="", bg=STB, fg=DIM2,
            font=(FONT, 8), anchor="e")
        self.time_lbl.pack(side="right", padx=8)
        self._tick_clock()

    def _tick_clock(self):
        now = datetime.datetime.now().strftime("%H:%M:%S")
        self.time_lbl.config(text=f"{now}  ")
        self.after(1000, self._tick_clock)

    def _set_status(self, txt: str):
        self.status_lbl.config(text=f"  {txt}")

    # ── Log helper ────────────────────────────────────────────────────────────
    def _log(self, tag: str, text: str):
        self.details.config(state=tk.NORMAL)
        self.details.insert(tk.END, text, tag)
        self.details.see(tk.END)

    # ── Show/hide password ───────────────────────────────────────────────────
    def _toggle_show(self):
        self._show_pw = not self._show_pw
        self.pw_entry.config(show="" if self._show_pw else "•")
        self.eye_btn.config(fg=CYAN if self._show_pw else DIM)

    # ── Live strength meter ──────────────────────────────────────────────────
    def _live_update(self, *_):
        pw = self.pw_var.get()
        self.char_count_lbl.config(
            text=f"  {len(pw)} character{'s' if len(pw) != 1 else ''}")

        if not pw:
            self.meter_var.set(0)
            self.meter_lbl.config(text="", fg=DIM)
            return

        level, _, _ = self.checker.assess(pw)
        score = SCORE_VALUE.get(level, 0)
        col   = LEVEL_COLOUR.get(level, DIM)

        self.meter_var.set(score)
        ttk.Style().configure(
            "Strength.Horizontal.TProgressbar",
            background=col, lightcolor=col, darkcolor=col)
        self.meter_lbl.config(text=f"  {level}", fg=col)

    # ── Main analysis ────────────────────────────────────────────────────────
    def _analyze(self):
        pw = self.pw_var.get()
        if not pw:
            messagebox.showwarning(APP_NAME, "Please enter a password first.")
            return

        level, checks, meta = self.checker.assess(pw)
        col = LEVEL_COLOUR.get(level, DIM)

        # Store for export
        self._last_level  = level
        self._last_checks = checks
        self._last_meta   = meta

        # Add to session history
        masked = "*" * min(len(pw), 4) + pw[4:4] if len(pw) > 4 else "*" * len(pw)
        masked = "*" * len(pw)
        entry  = f"  {level:<8}  {masked}  [{meta.get('entropy_bits', 0):.0f}b]"
        self._history.insert(0, {"pw": pw, "label": entry})
        self.hist_list.insert(0, entry)
        if len(self._history) > 20:
            self._history = self._history[:20]
            self.hist_list.delete(20, tk.END)

        # Result badge
        icons = {"STRONG": "●", "MEDIUM": "◑", "WEAK": "○", "CRITICAL": "◉"}
        self.level_var.set(f"  {icons.get(level, '?')}  {level}")
        self.level_lbl.config(fg=col)

        # Stat strip
        self._stat_labels["Entropy"].config(
            text=f"{meta.get('entropy_bits', 0):.1f} b")
        self._stat_labels["Online"].config(
            text=meta.get("online_time",  "N/A"))
        self._stat_labels["Offline"].config(
            text=meta.get("offline_time", "N/A"))
        self._stat_labels["Cluster"].config(
            text=meta.get("cluster_time", "N/A"))

        # Treeview
        for row in self.tree.get_children():
            self.tree.delete(row)
        for c in checks:
            tag  = "pass" if c["ok"] else "fail"
            stat = "✔  PASS" if c["ok"] else "✘  FAIL"
            self.tree.insert("", tk.END,
                             values=(c["criterion"], stat, c["details"]),
                             tags=(tag,))

        # Details log
        self.details.config(state=tk.NORMAL)
        self.details.delete("1.0", tk.END)

        w = 64
        sep = "─" * w

        self._log("sep",  f"  {sep}\n")
        self._log("hdr",  f"  {APP_NAME} {VERSION}  ·  Password Analysis Report\n")
        self._log("sep",  f"  {sep}\n")
        self._log("bold", f"  RESULT         :  ")
        self._log(level.lower() if level in ("STRONG",) else
                  "fail" if level in ("WEAK", "CRITICAL") else "warn",
                  f"{level}\n")

        dist = meta.get("distribution", {})
        self._log("sep",  f"  {sep}\n")
        self._log("hdr",  "  METRICS\n")
        self._log("info", f"  Entropy (Shannon)    :  {meta.get('entropy_bits', 0):.2f} bits"
                          f"  [{meta.get('entropy_grade', '')}]\n")
        self._log("info", f"  Charset pool size    :  {meta.get('charset_size', 0)} characters\n")
        self._log("info", f"  Password length      :  {len(pw)} characters\n")
        self._log("info", f"  Failed criteria      :  {meta.get('fails', 0)}\n")
        self._log("dist", f"  Char distribution    :  "
                          f"Upper:{dist.get('upper',0)}  "
                          f"Lower:{dist.get('lower',0)}  "
                          f"Digits:{dist.get('digit',0)}  "
                          f"Symbols:{dist.get('symbol',0)}  "
                          f"Unique:{dist.get('unique',0)}\n")

        self._log("sep",  f"  {sep}\n")
        self._log("hdr",  "  CRACK TIME ESTIMATES\n")
        self._log("info", f"  Online  (100 /sec)       :  {meta.get('online_time',  'N/A')}\n")
        self._log("info", f"  Offline GPU (10B /sec)   :  {meta.get('offline_time', 'N/A')}\n")
        self._log("info", f"  GPU Cluster (10T /sec)   :  {meta.get('cluster_time', 'N/A')}\n")

        self._log("sep",  f"  {sep}\n")
        self._log("hdr",  "  CRITERIA BREAKDOWN\n")
        for c in checks:
            if c["ok"]:
                self._log("pass", f"  [✔]  {c['criterion']:<32}  {c['details']}\n")
            else:
                self._log("fail", f"  [✘]  {c['criterion']:<32}  {c['details']}\n")

        notes = meta.get("notes", [])
        self._log("sep",  f"  {sep}\n")
        self._log("hdr",  "  RECOMMENDATIONS\n")
        if notes:
            for n in notes:
                tag = "pass" if n.startswith("Excellent") else "rec"
                self._log(tag, f"  →  {n}\n")
        else:
            self._log("pass", "  →  No improvements needed.\n")

        self._log("sep",  f"  {sep}\n")
        self._log("info", f"  Use  💾 EXPORT  to save this report.\n")

        self._set_status(
            f"Analysis complete  │  {level}"
            f"  │  Entropy: {meta.get('entropy_bits', 0):.1f} bits"
            f"  │  Online: {meta.get('online_time', 'N/A')}"
            f"  │  Ctrl+E to export")

    # ── Reset ─────────────────────────────────────────────────────────────────
    def _reset(self):
        self.pw_entry.delete(0, tk.END)
        for row in self.tree.get_children():
            self.tree.delete(row)
        self.details.config(state=tk.NORMAL)
        self.details.delete("1.0", tk.END)
        self._log("info", f"  {APP_NAME} {VERSION}  —  Ready.\n")
        self._log("info", "  Enter a password and press ▶ ANALYZE STRENGTH.\n")
        self.level_var.set("")
        self.meter_var.set(0)
        self.meter_lbl.config(text="", fg=DIM)
        self.char_count_lbl.config(text="  0 characters")
        for lbl in self._stat_labels.values():
            lbl.config(text="—")
        ttk.Style().configure(
            "Strength.Horizontal.TProgressbar",
            background=GREEN, lightcolor=GREEN, darkcolor=GREEN)
        self._last_level  = None
        self._last_checks = []
        self._last_meta   = {}
        self._set_status("Form reset.")
        self.pw_entry.focus_set()

    # ── Export results ────────────────────────────────────────────────────────
    def _export_results(self):
        if not self._last_level:
            messagebox.showwarning(APP_NAME,
                "Please analyze a password first, then export.")
            return
        ExportDialog(self, self.pw_var.get(),
                     self._last_level, self._last_checks, self._last_meta)

    # ── Show generator ────────────────────────────────────────────────────────
    def _show_generator(self):
        def on_use(pw: str):
            self.pw_entry.delete(0, tk.END)
            self.pw_entry.insert(0, pw)
            self.pw_entry.focus_set()
            if self._show_pw:
                pass  # already visible
            else:
                self.pw_entry.config(show="•")
            self._analyze()
        GeneratorDialog(self, on_use)

    # ── Show batch ────────────────────────────────────────────────────────────
    def _show_batch(self):
        BatchDialog(self, self.checker)

    # ── Show help ─────────────────────────────────────────────────────────────
    def _show_help(self):
        HelpDialog(self)

    # ── History load ──────────────────────────────────────────────────────────
    def _history_load(self, event):
        sel = self.hist_list.curselection()
        if not sel: return
        idx = sel[0]
        if idx < len(self._history):
            pw = self._history[idx]["pw"]
            self.pw_entry.delete(0, tk.END)
            self.pw_entry.insert(0, pw)
            self._analyze()

    # ── Keyboard shortcuts ────────────────────────────────────────────────────
    def _bind_shortcuts(self):
        self.bind("<Control-r>",         lambda e: self._reset())
        self.bind("<Control-R>",         lambda e: self._reset())
        self.bind("<Control-e>",         lambda e: self._export_results())
        self.bind("<Control-E>",         lambda e: self._export_results())
        self.bind("<Control-g>",         lambda e: self._show_generator())
        self.bind("<Control-G>",         lambda e: self._show_generator())
        self.bind("<Control-b>",         lambda e: self._show_batch())
        self.bind("<Control-B>",         lambda e: self._show_batch())
        self.bind("<Control-h>",         lambda e: self._show_help())
        self.bind("<Control-H>",         lambda e: self._show_help())
        self.bind("<F1>",                lambda e: self._show_help())
        self.bind("<Control-q>",         lambda e: self._safe_exit())
        self.bind("<Control-Q>",         lambda e: self._safe_exit())

    # ── Safe exit ─────────────────────────────────────────────────────────────
    def _safe_exit(self):
        if messagebox.askyesno(
            f"Exit — {APP_NAME}",
            f"Exit {APP_NAME} {VERSION}?\n\nSession history will be cleared.",
            icon="question"):
            self.destroy()
