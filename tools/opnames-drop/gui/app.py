"""Dark CustomTkinter window with drag & drop (tkinterdnd2).

Tabs: TABS lists one class per tool. Only "Opnames" exists now; later tabs (loudness check, dictionary, link-preview
images, tests) follow the same pattern: a class with `title`, `__init__(app)` and `build(parent)`, running its work on
a background thread and reporting through app.post(callable).
"""
import os, queue, subprocess, sys, threading, time, zipfile
from tkinter import filedialog

import customtkinter as ctk

try:
    from tkinterdnd2 import DND_FILES, TkinterDnD
except Exception:                                   # window still works without drag & drop (Browse…)
    TkinterDnD = None

from ingest import config, pipeline, runtime, zipcheck

ACCENT, ACCENT_HOVER = "#E07020", "#B85A16"         # the site's Dutch orange
OK, WARN, ERR, DIM = "#7BC47F", "#E8C35A", "#F07B6E", "#9AA0A6"
BG, CARD, LINE = "#16181C", "#1F2228", "#3A3F47"
MONO = ("Cascadia Mono", 12) if os.name == "nt" else ("DejaVu Sans Mono", 11)


def open_path(p):
    if os.name == "nt":
        os.startfile(p)                             # noqa: Windows only
    else:
        subprocess.Popen(["open" if sys.platform == "darwin" else "xdg-open", p])


def fmt_time(s):
    s = int(s)
    return f"{s // 60}:{s % 60:02d}"


class OpnamesTab:
    title = "Opnames"

    def __init__(self, app):
        self.app, self.cfg = app, app.cfg
        self.zip_path = ""
        self.thread = None
        self.cancel = threading.Event()
        self.t0 = 0.0
        self.summary = None

    # ------------------------------------------------------------------ layout
    def build(self, p):
        p.grid_columnconfigure(0, weight=1)
        p.grid_rowconfigure(5, weight=1)

        self.drop = ctk.CTkFrame(p, fg_color=CARD, border_width=2, border_color=LINE, corner_radius=14, height=120)
        self.drop.grid(row=0, column=0, sticky="ew", padx=4, pady=(4, 10))
        self.drop.grid_columnconfigure(0, weight=1)
        self.drop_title = ctk.CTkLabel(self.drop, text="Sleep je leernl-opnames-….zip hierheen", font=ctk.CTkFont(size=17, weight="bold"))
        self.drop_title.grid(row=0, column=0, padx=16, pady=(18, 0))
        self.drop_sub = ctk.CTkLabel(self.drop, text="Drop your recordings zip here — or", text_color=DIM)
        self.drop_sub.grid(row=1, column=0, padx=16, pady=(2, 4))
        ctk.CTkButton(self.drop, text="Browse…", width=110, fg_color="transparent", border_width=1, border_color=LINE,
                      hover_color="#2A2E35", command=self.browse).grid(row=2, column=0, pady=(0, 16))
        if TkinterDnD:
            for w in (self.drop, self.drop_title, self.drop_sub):
                w.drop_target_register(DND_FILES)
                w.dnd_bind("<<Drop>>", self.on_drop)
                w.dnd_bind("<<DropEnter>>", lambda e: self.hover(True))
                w.dnd_bind("<<DropLeave>>", lambda e: self.hover(False))
        else:
            self.drop_sub.configure(text="(drag & drop unavailable — use Browse…)")

        repo = ctk.CTkFrame(p, fg_color="transparent")
        repo.grid(row=1, column=0, sticky="ew", padx=4)
        repo.grid_columnconfigure(1, weight=1)
        ctk.CTkLabel(repo, text="Repo", width=50, anchor="w").grid(row=0, column=0)
        self.repo_var = ctk.StringVar(value=self.cfg["repo"])
        self.repo_entry = ctk.CTkEntry(repo, textvariable=self.repo_var)
        self.repo_entry.grid(row=0, column=1, sticky="ew", padx=(0, 8))
        self.repo_entry.bind("<FocusOut>", lambda e: self.set_repo(self.repo_var.get()))
        self.repo_entry.bind("<Return>", lambda e: self.set_repo(self.repo_var.get()))
        ctk.CTkButton(repo, text="Choose…", width=90, fg_color="transparent", border_width=1, border_color=LINE,
                      hover_color="#2A2E35", command=self.choose_repo).grid(row=0, column=2)
        self.repo_state = ctk.CTkLabel(repo, text="", anchor="w", text_color=DIM)
        self.repo_state.grid(row=1, column=1, sticky="w", pady=(2, 0))

        act = ctk.CTkFrame(p, fg_color="transparent")
        act.grid(row=2, column=0, sticky="ew", padx=4, pady=(10, 6))
        act.grid_columnconfigure(2, weight=1)
        self.go = ctk.CTkButton(act, text="Process", width=140, height=38, fg_color=ACCENT, hover_color=ACCENT_HOVER,
                                font=ctk.CTkFont(size=15, weight="bold"), command=self.start)
        self.go.grid(row=0, column=0)
        self.stop = ctk.CTkButton(act, text="Stop", width=80, height=38, fg_color="transparent", border_width=1,
                                  border_color=LINE, hover_color="#2A2E35", command=self.request_stop, state="disabled")
        self.stop.grid(row=0, column=1, padx=8)
        self.overwrite = ctk.CTkSwitch(act, text="Overwrite existing files", progress_color=ACCENT, command=self.save_switch)
        if self.cfg["overwrite_existing"]:
            self.overwrite.select()
        self.overwrite.grid(row=0, column=3, sticky="e")

        prog = ctk.CTkFrame(p, fg_color="transparent")
        prog.grid(row=3, column=0, sticky="ew", padx=4, pady=(4, 0))
        prog.grid_columnconfigure(0, weight=1)
        self.bar = ctk.CTkProgressBar(prog, progress_color=ACCENT, height=10)
        self.bar.set(0)
        self.bar.grid(row=0, column=0, columnspan=2, sticky="ew")
        self.now = ctk.CTkLabel(prog, text="Waiting for a zip", anchor="w", text_color=DIM)
        self.now.grid(row=1, column=0, sticky="w", pady=(4, 0))
        self.clock = ctk.CTkLabel(prog, text="0:00", anchor="e", text_color=DIM, font=ctk.CTkFont(family=MONO[0], size=MONO[1] + 1))
        self.clock.grid(row=1, column=1, sticky="e", pady=(4, 0))

        ctk.CTkLabel(p, text="Log", anchor="w", text_color=DIM).grid(row=4, column=0, sticky="w", padx=6, pady=(8, 0))
        self.log = ctk.CTkTextbox(p, fg_color=CARD, font=ctk.CTkFont(family=MONO[0], size=MONO[1]), wrap="none", height=180)
        self.log.grid(row=5, column=0, sticky="nsew", padx=4)
        self.log.tag_config("warn", foreground=WARN)
        self.log.tag_config("error", foreground=ERR)
        self.log.tag_config("ok", foreground=OK)
        self.log.configure(state="disabled")

        end = ctk.CTkFrame(p, fg_color="transparent")
        end.grid(row=6, column=0, sticky="ew", padx=4, pady=(10, 4))
        end.grid_columnconfigure(0, weight=1)
        self.result = ctk.CTkLabel(end, text="", anchor="w", font=ctk.CTkFont(weight="bold"))
        self.result.grid(row=0, column=0, sticky="w")
        for i, (label, cmd) in enumerate((("Clean staging", self.clean), ("Open log", self.open_log),
                                          ("Open Repo Folder", self.open_repo))):
            ctk.CTkButton(end, text=label, width=10, fg_color=ACCENT if i == 2 else "transparent",
                          hover_color=ACCENT_HOVER if i == 2 else "#2A2E35", border_width=0 if i == 2 else 1,
                          border_color=LINE, command=cmd).grid(row=0, column=1 + i, padx=(8, 0))
        self.set_repo(self.cfg["repo"], save=False)

    # ------------------------------------------------------------------ helpers
    def write(self, text, level="info"):
        self.log.configure(state="normal")
        self.log.insert("end", text + "\n", () if level == "info" else (level,))
        self.log.see("end")
        self.log.configure(state="disabled")

    def hover(self, on):
        self.drop.configure(border_color=ACCENT if on else LINE)

    def set_repo(self, path, save=True):
        path = os.path.normpath(path.strip()) if path.strip() else ""
        self.repo_var.set(path)
        problem = runtime.check_repo(path)
        self.repo_state.configure(text=problem or "✓ DutchA1A2 repo — writes to public/audio/, staging in .tmp/opnames/",
                                  text_color=ERR if problem else OK)
        if save and path != self.cfg["repo"]:
            self.cfg["repo"] = path
            self.app.save_cfg()
        return not problem

    def choose_repo(self):
        d = filedialog.askdirectory(initialdir=self.cfg["repo"] if os.path.isdir(self.cfg["repo"]) else None,
                                    title="DutchA1A2 repo folder")
        if d:
            self.set_repo(d)

    def save_switch(self):
        self.cfg["overwrite_existing"] = bool(self.overwrite.get())
        self.app.save_cfg()

    def browse(self):
        f = filedialog.askopenfilename(title="leernl-opnames zip", filetypes=[("Opnamestudio zip", "*.zip"), ("All files", "*.*")])
        if f:
            self.pick(f)

    def on_drop(self, e):
        self.hover(False)
        files = self.app.tk.splitlist(e.data)
        if files:
            self.pick(files[0])

    def pick(self, path):
        if self.thread and self.thread.is_alive():
            return
        path = os.path.abspath(path)
        if not zipfile.is_zipfile(path):
            self.write(f"Not a zip file: {path}", "error"); return
        self.zip_path = path
        self.drop_title.configure(text=os.path.basename(path))
        self.drop_sub.configure(text="checking…", text_color=DIM)
        cfg = dict(self.app.reload_cfg())

        def look():
            try:
                plan = zipcheck.inspect(path, cfg)
                n_nl = sum(t.variant == "native" for t in plan.takes)
                msg = (f"{len(plan.takes)} recordings ({n_nl} Dutch, {len(plan.takes) - n_nl} accent) · "
                       f"{len(plan.silences)} silent take(s)", OK)
                warns = plan.warnings
            except zipcheck.ZipProblem as ex:
                msg, warns = (str(ex), ERR), []
            self.app.post(lambda: self._looked(path, msg, warns))
        threading.Thread(target=look, daemon=True).start()

    def _looked(self, path, msg, warns):
        if path != self.zip_path:
            return
        self.drop_sub.configure(text=msg[0], text_color=msg[1])
        if msg[1] == OK:
            self.now.configure(text="Ready — press Process", text_color="#E3E3E3")
        for w in warns:
            self.write(w, "warn")

    # ------------------------------------------------------------------ run
    def start(self):
        if self.thread and self.thread.is_alive():
            return
        if not self.zip_path:
            self.write("Drop a leernl-opnames zip first.", "warn"); return
        if not self.set_repo(self.repo_var.get()):
            self.write("Choose the DutchA1A2 repo folder first.", "error"); return
        cfg = self.app.reload_cfg()
        cfg["overwrite_existing"] = bool(self.overwrite.get())
        self.log.configure(state="normal"); self.log.delete("1.0", "end"); self.log.configure(state="disabled")
        self.result.configure(text="")
        self.bar.set(0)
        self.cancel.clear()
        self.go.configure(state="disabled"); self.stop.configure(state="normal")
        self.t0 = time.time()
        q = self.app.events

        def emit(kind, **d):
            q.put((self.on_event, kind, d))
        self.thread = threading.Thread(target=pipeline.run, args=(cfg, self.zip_path, emit, self.cancel), daemon=True)
        self.thread.start()
        self.tick()

    def request_stop(self):
        self.cancel.set()
        self.stop.configure(state="disabled")
        self.now.configure(text="Stopping after the takes that are running…")

    def tick(self):
        if self.thread and self.thread.is_alive():
            self.clock.configure(text=fmt_time(time.time() - self.t0))
            self.app.after(500, self.tick)

    def on_event(self, kind, d):
        if kind == "log":
            self.write(d["text"], d["level"])
        elif kind == "progress":
            total = max(1, d["total"])
            self.bar.set(d["done"] / total)
            el = time.time() - self.t0
            self.now.configure(text=f"{d['done']} / {d['total']}" + (f"  ·  {d['name']}" if d["name"] else ""), text_color="#E3E3E3")
            self.clock.configure(text=fmt_time(el))
        elif kind == "finished":
            s = self.summary = d["summary"]
            self.go.configure(state="normal"); self.stop.configure(state="disabled")
            self.clock.configure(text=fmt_time(time.time() - self.t0))
            if s["error"]:
                self.result.configure(text=f"Stopped: {s['error']}", text_color=ERR)
                self.now.configure(text="Failed", text_color=ERR)
                return
            text = f"Processed {s['processed']} · skipped {s['skipped']} · failed {s['failed']} · renamed {s['renamed']}"
            if "flagged" in s:
                text += f" · {s['flagged']} to check" if s["flagged"] else " · review: all fine"
            if s["cancelled"]:
                text += " · stopped early"
            self.result.configure(text=text, text_color=ERR if s["failed"] else (WARN if s["cancelled"] else OK))
            self.now.configure(text=f"{s['processed'] + s['skipped'] + s['failed']} / {s['total']}  ·  done", text_color=OK)
            if s["processed"]:
                self.write(f"✓ {s['processed']} file(s) in public/audio — check and push them in GitHub Desktop.", "ok")

    def clean(self):
        if self.thread and self.thread.is_alive():
            return
        repo = self.repo_var.get()
        if runtime.check_repo(repo):
            return
        n = pipeline.clean_stage(repo)
        self.write(f"Staging cleaned ({n} folder(s) removed from .tmp/opnames/).")

    def open_log(self):
        p = os.path.join(pipeline.stage_root(self.repo_var.get()), "last-run.log")
        if os.path.exists(p):
            open_path(p)
        else:
            self.write("No log yet.", "warn")

    def open_repo(self):
        if os.path.isdir(self.repo_var.get()):
            open_path(self.repo_var.get())


TABS = [OpnamesTab]


class App(ctk.CTk if TkinterDnD is None else type("Base", (ctk.CTk, TkinterDnD.DnDWrapper), {})):
    def __init__(self):
        super().__init__()
        if TkinterDnD is not None:
            self.TkdndVersion = TkinterDnD._require(self)
        self.cfg = config.load()
        self.events = queue.Queue()
        self.title("LeerNL · opnames-ingest")
        self.configure(fg_color=BG)
        self.minsize(640, 560)
        self.geometry(self.cfg["window"].get("geometry") or "760x700")
        head = ctk.CTkFrame(self, fg_color="transparent")
        head.pack(fill="x", padx=18, pady=(14, 0))
        ctk.CTkLabel(head, text="Opnames importeren", font=ctk.CTkFont(size=22, weight="bold")).pack(side="left")
        ctk.CTkLabel(head, text="  denoise + import Opnamestudio zips", text_color=DIM).pack(side="left", pady=(6, 0))
        tabs = ctk.CTkTabview(self, fg_color=BG, segmented_button_selected_color=ACCENT,
                              segmented_button_selected_hover_color=ACCENT_HOVER)
        tabs.pack(fill="both", expand=True, padx=12, pady=(4, 12))
        self.tabs = []
        for cls in TABS:
            t = cls(self)
            t.build(tabs.add(cls.title))
            self.tabs.append(t)
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.after(80, self.poll)

    def post(self, fn):
        """Run fn on the UI thread (from any thread)."""
        self.events.put((lambda kind, d: fn(), None, None))

    def poll(self):
        try:
            for _ in range(200):
                fn, kind, d = self.events.get_nowait()
                fn(kind, d)
        except queue.Empty:
            pass
        self.after(80, self.poll)

    def reload_cfg(self):
        """Config is read again before every run, so edits in opnames.config.json apply without a restart."""
        try:
            fresh = config.load()
            fresh["repo"] = self.cfg["repo"]
            fresh["overwrite_existing"] = self.cfg["overwrite_existing"]
            self.cfg.clear(); self.cfg.update(fresh)
        except Exception as e:
            self.tabs[0].write(f"opnames.config.json could not be read ({e}) — using the last good settings", "error")
        return self.cfg

    def save_cfg(self):
        try:
            config.save(self.cfg)
        except OSError as e:
            self.tabs[0].write(f"Could not save opnames.config.json: {e}", "error")

    def close(self):
        if any(t.thread and t.thread.is_alive() for t in self.tabs if hasattr(t, "thread")):
            for t in self.tabs:
                getattr(t, "cancel", threading.Event()).set()
        self.cfg["window"]["geometry"] = self.geometry()
        self.save_cfg()
        self.destroy()


def main():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("dark-blue")
    App().mainloop()
