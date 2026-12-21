

from .deps import csv, datetime, filedialog, io, messagebox, tk, ttk
from .constants import APP_NAME, BG, BORDER, BTN_BG, CYAN, DIM, ENTRY_BG, FONT, GREEN, HOVER_BG, RED, SB, WHITE, YELLOW
from .engine import PasswordStrengthChecker

# ═══════════════════════════════════════════════════════════════════════════════
#  BATCH ANALYSIS DIALOG
# ═══════════════════════════════════════════════════════════════════════════════

class BatchDialog(tk.Toplevel):
    """Analyze multiple passwords at once."""

    def __init__(self, parent, checker: PasswordStrengthChecker):
        super().__init__(parent)
        self.title(f"Batch Analysis — {APP_NAME}")
        self.geometry("760x560")
        self.configure(bg=BG)
        self.transient(parent)
        self.resizable(True, True)
        self.minsize(640, 420)
        self.checker = checker
        self._results = []
        self._center()
        self._build()
        self.bind("<Escape>", lambda e: self.destroy())

    def _center(self):
        self.update_idletasks()
        px = self.master.winfo_x() + self.master.winfo_width()  // 2
        py = self.master.winfo_y() + self.master.winfo_height() // 2
        self.geometry(f"+{px - 380}+{py - 280}")

    def _build(self):
        hdr = tk.Frame(self, bg=SB, height=48)
        hdr.pack(fill="x"); hdr.pack_propagate(False)
        tk.Label(hdr, text="📋  Batch Password Analysis",
                 fg=CYAN, bg=SB, font=(FONT, 12, "bold")).pack(
                 side="left", padx=16, pady=10)
        tk.Frame(self, bg=BORDER, height=1).pack(fill="x")

        main = tk.Frame(self, bg=BG)
        main.pack(expand=True, fill="both", padx=16, pady=12)

        # Input area
        tk.Label(main, text="+-- PASTE PASSWORDS  (one per line, max 100)",
                 fg=YELLOW, bg=BG, font=(FONT, 8, "bold"),
                 anchor="w").pack(fill="x", pady=(0, 4))

        self.input_text = tk.Text(
            main, bg=ENTRY_BG, fg=WHITE, insertbackground=CYAN,
            font=(FONT, 10), relief=tk.FLAT,
            highlightthickness=1, highlightcolor=CYAN,
            highlightbackground=BORDER,
            height=8)
        self.input_text.pack(fill="x")

        btn_row = tk.Frame(main, bg=BG)
        btn_row.pack(fill="x", pady=(8, 0))

        def mkbtn(parent, text, cmd, fg=WHITE, bg=BTN_BG, bold=False):
            tk.Button(parent, text=text, command=cmd,
                      fg=fg, bg=bg, relief=tk.FLAT, cursor="hand2",
                      font=(FONT, 9, "bold" if bold else "normal"),
                      highlightthickness=1, highlightbackground=BORDER,
                      activebackground=HOVER_BG).pack(
                      side="left", padx=(0, 8), ipady=4)

        mkbtn(btn_row, "  ▶  Analyze All  ",
              self._run, fg=BG, bg=CYAN, bold=True)
        mkbtn(btn_row, "  💾  Export CSV  ", self._export_csv)
        mkbtn(btn_row, "  ✕  Clear  ",       self._clear)

        self.count_lbl = tk.Label(btn_row, text="",
                                   fg=DIM, bg=BG, font=(FONT, 8))
        self.count_lbl.pack(side="right")

        # Results table
        tk.Frame(main, bg=BORDER, height=1).pack(fill="x", pady=(10, 6))
        tk.Label(main, text="+-- RESULTS",
                 fg=YELLOW, bg=BG, font=(FONT, 8, "bold"),
                 anchor="w").pack(fill="x", pady=(0, 4))

        cols = ("#", "Password (masked)", "Level", "Entropy", "Fails",
                "Online Crack", "Offline Crack")
        self.tree = ttk.Treeview(main, columns=cols, show="headings")
        widths    = [30, 180, 80, 90, 50, 150, 150]
        for col, w in zip(cols, widths):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w, anchor="w", minwidth=40)

        self.tree.tag_configure("STRONG",   foreground=GREEN)
        self.tree.tag_configure("MEDIUM",   foreground=YELLOW)
        self.tree.tag_configure("WEAK",     foreground=RED)
        self.tree.tag_configure("CRITICAL", foreground=RED)

        vsb = ttk.Scrollbar(main, orient="vertical",   command=self.tree.yview)
        hsb = ttk.Scrollbar(main, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        self.tree.pack(side="left", expand=True, fill="both")
        vsb.pack(side="left", fill="y")

    def _run(self):
        lines = self.input_text.get("1.0", tk.END).strip().splitlines()
        lines = [l for l in lines if l.strip()][:100]
        if not lines:
            messagebox.showwarning(APP_NAME, "Paste at least one password.", parent=self)
            return

        for row in self.tree.get_children():
            self.tree.delete(row)
        self._results.clear()

        for i, pw in enumerate(lines, 1):
            level, _, meta = self.checker.assess(pw)
            masked = "*" * len(pw)
            row_data = (
                i, masked, level,
                f"{meta.get('entropy_bits', 0):.1f} bits",
                meta.get("fails", 0),
                meta.get("online_time",  "N/A"),
                meta.get("offline_time", "N/A"),
            )
            self.tree.insert("", tk.END, values=row_data, tags=(level,))
            self._results.append({"masked": masked, "level": level, "meta": meta})

        self.count_lbl.config(text=f"  {len(lines)} passwords analyzed")

    def _export_csv(self):
        if not self._results:
            messagebox.showwarning(APP_NAME, "Run analysis first.", parent=self)
            return
        ts   = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        path = filedialog.asksaveasfilename(
            parent=self, title="Save Batch Results",
            initialfile=f"{APP_NAME}_batch_{ts}.csv",
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv"), ("All Files", "*.*")])
        if not path: return
        out = io.StringIO()
        w   = csv.writer(out)
        w.writerow(["#", "Password", "Level", "Entropy_Bits",
                    "Failed_Criteria", "Online_Crack", "Offline_Crack", "Cluster_Crack"])
        for i, r in enumerate(self._results, 1):
            w.writerow([
                i, r["masked"], r["level"],
                f"{r['meta'].get('entropy_bits', 0):.2f}",
                r["meta"].get("fails", 0),
                r["meta"].get("online_time",  "N/A"),
                r["meta"].get("offline_time", "N/A"),
                r["meta"].get("cluster_time", "N/A"),
            ])
        try:
            with open(path, "w", newline="", encoding="utf-8") as f:
                f.write(out.getvalue())
            messagebox.showinfo(APP_NAME, f"Batch CSV saved!\n\n{path}", parent=self)
        except Exception as e:
            messagebox.showerror(APP_NAME, f"Save failed:\n{e}", parent=self)

    def _clear(self):
        self.input_text.delete("1.0", tk.END)
        for row in self.tree.get_children():
            self.tree.delete(row)
        self._results.clear()
        self.count_lbl.config(text="")
