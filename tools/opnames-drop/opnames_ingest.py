"""opnames-ingest — denoise and import leernl-opnames-*.zip exports into the DutchA1A2 repo.

    opnames-ingest.exe                       window (drag & drop)
    python opnames_ingest.py                 same, from source
    python opnames_ingest.py --cli ZIP [--repo PATH] [--config PATH]   no window, prints the log
"""
import argparse, multiprocessing, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)


def cli(argv):
    from ingest import config, pipeline
    ap = argparse.ArgumentParser(prog="opnames_ingest.py --cli")
    ap.add_argument("zip"); ap.add_argument("--repo"); ap.add_argument("--config")
    a = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):    # a Windows console/pipe may be cp1252: never crash on "→" or "—"
        if stream is not None and hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")
    cfg = config.load(a.config)
    if a.repo:
        cfg["repo"] = a.repo

    def emit(kind, **d):
        if sys.stdout is None:                 # windowed .exe has no console; the log file still gets everything
            return
        if kind == "log":
            print(("! " if d["level"] != "info" else "  ") + d["text"], flush=True)
        elif kind == "progress" and d["name"] and (d["done"] % 25 == 0 or d["done"] == d["total"]):
            print(f"  [{d['done']} / {d['total']}]", flush=True)
    s = pipeline.run(cfg, os.path.abspath(a.zip), emit)
    return 1 if s["error"] or s["failed"] else 0


def main():
    multiprocessing.freeze_support()          # required for worker processes in the frozen .exe
    for name in ("stdout", "stderr"):          # windowed .exe has no console; tools/audio/*.py still print
        if getattr(sys, name) is None:
            setattr(sys, name, open(os.devnull, "w", encoding="utf-8"))
    if "--cli" in sys.argv:
        args = [x for x in sys.argv[1:] if x != "--cli"]
        sys.exit(cli(args))
    from gui.app import main as gui_main
    gui_main()


if __name__ == "__main__":
    main()
