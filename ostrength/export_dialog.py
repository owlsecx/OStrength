

from .deps import datetime, filedialog, messagebox, tk
from .constants import APP_NAME, BG, BORDER, BTN_BG, CYAN, DIM, FONT, SB, WHITE, YELLOW
from .export import ResultExporter

# ═══════════════════════════════════════════════════════════════════════════════
#  EXPORT DIALOG
# ═══════════════════════════════════════════════════════════════════════════════

class ExportDialog(tk.Toplevel):
    """Let the user choose export format, then save."""

    FORMATS = [
        ("TXT",  "Plain Text (.txt)",         ".txt"),
        ("JSON", "JSON Data (.json)",          ".json"),
        ("CSV",  "CSV Spreadsheet (.csv)",     ".csv"),
        ("HTML", "HTML Report (.html)",        ".html"),
    ]

    def __init__(self, parent, password, level, checks, meta):
        super().__init__(parent)
        self.title(f"Export Results — {APP_NAME}")
        self.geometry("400x310")
        self.configure(bg=BG)
        self.transient(parent)
        self.grab_set()
        self.resizable(False, False)
        self._pw     = password
        self._level  = level
        self._checks = checks
        self._meta   = meta
        self._fmt    = tk.StringVar(value="HTML")
        self._center()
        self._build()
        self.bind("<Escape>", lambda e: self.destroy())

    def _center(self):
        self.update_idletasks()
        px = self.master.winfo_x() + self.master.winfo_width()  // 2
        py = self.master.winfo_y() + self.master.winfo_height() // 2
        self.geometry(f"+{px - 200}+{py - 155}")

    def _build(self):
        hdr = tk.Frame(self, bg=SB, height=48)
        hdr.pack(fill="x"); hdr.pack_propagate(False)
        tk.Label(hdr, text="💾  Export Analysis Results",
                 fg=CYAN, bg=SB, font=(FONT, 11, "bold")).pack(
                 side="left", padx=16, pady=10)
        tk.Frame(self, bg=BORDER, height=1).pack(fill="x")

        body = tk.Frame(self, bg=BG, padx=28, pady=20)
        body.pack(expand=True, fill="both")

        tk.Label(body, text="+-- SELECT EXPORT FORMAT",
                 fg=YELLOW, bg=BG, font=(FONT, 8, "bold"),
                 anchor="w").pack(fill="x", pady=(0, 10))

        for key, label, _ in self.FORMATS:
            row = tk.Frame(body, bg=BG)
            row.pack(fill="x", pady=3)
            rb = tk.Radiobutton(row, text=f"  {label}", variable=self._fmt, value=key,
                                bg=BG, fg=WHITE, selectcolor=BG,
                                activebackground=BG, activeforeground=CYAN,
                                font=(FONT, 9), cursor="hand2")
            rb.pack(side="left")

        tk.Frame(body, bg=BORDER, height=1).pack(fill="x", pady=(14, 0))
        tk.Label(body, text="  Password is always stored masked (***)",
                 fg=DIM, bg=BG, font=(FONT, 7)).pack(fill="x", pady=(4, 0))

        btn_row = tk.Frame(body, bg=BG)
        btn_row.pack(fill="x", pady=(14, 0))
        tk.Button(btn_row, text="  Cancel  ", command=self.destroy,
                  fg=DIM, bg=BTN_BG, relief=tk.FLAT, cursor="hand2",
                  font=(FONT, 9), highlightthickness=1,
                  highlightbackground=BORDER).pack(side="left", ipady=5, padx=(0, 8))
        tk.Button(btn_row, text="  💾  Save File  ",
                  command=self._save,
                  fg=BG, bg=CYAN, relief=tk.FLAT, cursor="hand2",
                  font=(FONT, 9, "bold")).pack(side="left", expand=True,
                                               fill="x", ipady=5)

    def _save(self):
        fmt = self._fmt.get()
        exporter = ResultExporter()
        ext_map  = {k: ext for k, _, ext in self.FORMATS}
        ext      = ext_map.get(fmt, ".txt")
        ts       = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        default  = f"{APP_NAME}_report_{ts}{ext}"

        filetypes = [(label, f"*{ext2}") for _, label, ext2 in self.FORMATS]
        filetypes.append(("All Files", "*.*"))

        path = filedialog.asksaveasfilename(
            parent=self,
            title="Save Analysis Report",
            initialfile=default,
            defaultextension=ext,
            filetypes=filetypes)

        if not path:
            return

        if fmt == "TXT":
            content = exporter.to_txt(self._pw, self._level, self._checks, self._meta)
            mode = "w"
        elif fmt == "JSON":
            content = exporter.to_json(self._pw, self._level, self._checks, self._meta)
            mode = "w"
        elif fmt == "CSV":
            content = exporter.to_csv(self._pw, self._level, self._checks, self._meta)
            mode = "w"
        elif fmt == "HTML":
            content = exporter.to_html(self._pw, self._level, self._checks, self._meta)
            mode = "w"
        else:
            content = exporter.to_txt(self._pw, self._level, self._checks, self._meta)
            mode = "w"

        try:
            with open(path, mode, encoding="utf-8") as f:
                f.write(content)
            messagebox.showinfo(APP_NAME,
                f"Report saved successfully!\n\n{path}",
                parent=self)
            self.destroy()
        except Exception as e:
            messagebox.showerror(APP_NAME, f"Save failed:\n{e}", parent=self)
