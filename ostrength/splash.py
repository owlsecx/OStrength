

from .deps import tk, ttk
from .constants import APP_NAME, BG, BORDER, CYAN, DEV, DIM, FONT, MAGENTA, SITE, TAGLINE, VERSION

# ═══════════════════════════════════════════════════════════════════════════════
#  SPLASH SCREEN
# ═══════════════════════════════════════════════════════════════════════════════

class SplashScreen(tk.Toplevel):
    """Animated splash screen shown on startup."""

    def __init__(self, parent):
        super().__init__(parent)
        self.overrideredirect(True)
        self.configure(bg=BG)
        self.attributes("-topmost", True)
        w, h = 540, 300
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f"{w}x{h}+{(sw-w)//2}+{(sh-h)//2}")

        # Border frame
        border_frame = tk.Frame(self, bg=CYAN, padx=2, pady=2)
        border_frame.pack(expand=True, fill="both")
        inner = tk.Frame(border_frame, bg=BG)
        inner.pack(expand=True, fill="both")

        tk.Label(inner, text="🦉", bg=BG, fg=CYAN,
                 font=(FONT, 42)).pack(pady=(24, 4))
        tk.Label(inner, text=APP_NAME, bg=BG, fg=CYAN,
                 font=(FONT, 26, "bold")).pack()
        tk.Label(inner, text=TAGLINE, bg=BG, fg=MAGENTA,
                 font=(FONT, 10)).pack(pady=(2, 0))
        tk.Label(inner, text=f"{DEV}  ·  {SITE}  ·  {VERSION}", bg=BG, fg=DIM,
                 font=(FONT, 8)).pack(pady=(4, 0))

        self.progress_var = tk.DoubleVar(value=0)
        pbar = ttk.Progressbar(inner, variable=self.progress_var,
                                maximum=100, mode="determinate",
                                style="Splash.Horizontal.TProgressbar")
        pbar.pack(fill="x", padx=40, pady=(20, 8))
        self.status_lbl = tk.Label(inner, text="Initializing…",
                                   bg=BG, fg=DIM, font=(FONT, 8))
        self.status_lbl.pack()

        s = ttk.Style()
        s.configure("Splash.Horizontal.TProgressbar",
                    troughcolor=BORDER, background=CYAN,
                    lightcolor=CYAN, darkcolor=CYAN)

        self._steps = [
            (15,  "Loading security engine…"),
            (35,  "Indexing common passwords…"),
            (55,  "Preparing keyboard patterns…"),
            (70,  "Building analysis modules…"),
            (85,  "Initializing export engine…"),
            (100, "Ready!"),
        ]
        self._step_idx = 0
        self._animate()

    def _animate(self):
        if self._step_idx < len(self._steps):
            val, msg = self._steps[self._step_idx]
            self.progress_var.set(val)
            self.status_lbl.config(text=msg)
            self._step_idx += 1
            self.after(200, self._animate)
        else:
            self.after(300, self.destroy)
