"""Load the repo's own tools/audio/import_studio.py, find ffmpeg, keep child consoles hidden on Windows."""
import hashlib, importlib.util, os, shutil, subprocess, sys

from .config import app_dir

_patched = False


def hide_consoles():
    """In a windowed .exe every ffmpeg call would flash a console window; add CREATE_NO_WINDOW to subprocess.run.
    Only the window flag changes — arguments and results are untouched."""
    global _patched
    if os.name != "nt" or _patched:
        return
    orig = subprocess.run

    def run(*a, **kw):
        kw.setdefault("creationflags", 0x08000000)   # CREATE_NO_WINDOW
        return orig(*a, **kw)
    subprocess.run = run
    _patched = True


def bundled_dir():
    return getattr(sys, "_MEIPASS", "")


def find_ffmpeg(configured=""):
    exe = "ffmpeg.exe" if os.name == "nt" else "ffmpeg"
    candidates = [configured] if configured else []
    if bundled_dir():
        candidates.append(os.path.join(bundled_dir(), "ffmpeg", exe))
    candidates += [os.path.join(app_dir(), exe), os.path.join(app_dir(), "ffmpeg", exe), shutil.which("ffmpeg") or ""]
    for c in candidates:
        if c and os.path.isfile(c):
            return os.path.abspath(c)
    return ""


def use_ffmpeg(path):
    """import_studio.py calls plain `ffmpeg`, so put the chosen one first on PATH (inherited by worker processes)."""
    d = os.path.dirname(path)
    if d and d not in os.environ.get("PATH", "").split(os.pathsep)[:1]:
        os.environ["PATH"] = d + os.pathsep + os.environ.get("PATH", "")
    hide_consoles()
    r = subprocess.run([path, "-version"], capture_output=True, text=True)
    return (r.stdout.splitlines() or ["ffmpeg ?"])[0]


def studio_path(repo):
    """The repo's own import_studio.py; the copy bundled into the .exe only when the repo has none."""
    own = os.path.join(repo, "tools", "audio", "import_studio.py")
    if os.path.isfile(own):
        return own, "repo"
    b = os.path.join(bundled_dir() or os.path.join(app_dir(), "..", "audio"), *(["bundled"] if bundled_dir() else []), "import_studio.py")
    if os.path.isfile(b):
        return os.path.abspath(b), "bundled"
    raise FileNotFoundError("tools/audio/import_studio.py not found in the repo folder")


def load_studio(path):
    if "import_studio" in sys.modules and getattr(sys.modules["import_studio"], "__file__", "") == path:
        return sys.modules["import_studio"]
    spec = importlib.util.spec_from_file_location("import_studio", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["import_studio"] = mod
    spec.loader.exec_module(mod)
    return mod


def load_review(path):
    """tools/audio/review.py from the repo (it imports import_studio, which is already loaded under that name)."""
    if "review" in sys.modules and getattr(sys.modules["review"], "__file__", "") == path:
        return sys.modules["review"]
    spec = importlib.util.spec_from_file_location("review", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["review"] = mod
    spec.loader.exec_module(mod)
    return mod


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()[:12]


def check_repo(repo):
    if not repo or not os.path.isdir(repo):
        return "repo folder not found"
    for need in (os.path.join("tools", "audio", "import_studio.py"), "public"):
        if not os.path.exists(os.path.join(repo, need)):
            return f"this isn't the DutchA1A2 repo (missing {need})"
    return ""
