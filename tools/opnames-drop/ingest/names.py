"""File-name guards for files that end up in Git and get checked out on Windows."""
import re

# Windows can't create these as a file name, whatever the extension: nul.nl.mp3 is "NUL". Superscript digits too.
RESERVED = {"con", "prn", "aux", "nul"} | {f"{p}{d}" for p in ("com", "lpt") for d in "123456789¹²³"}
SAFE = re.compile(r"^[a-z0-9][a-z0-9-]*$")     # the site's slugs (audio_slug in layout.php) and group folders
RENAMED = re.compile(r"^[a-z0-9][a-z0-9_-]*$")  # a rename target may also carry the "_" fallback suffix


def stem(name):
    """Part before the first dot — what Windows compares: 'nul.nl.mp3' → 'nul'."""
    return name.split(".", 1)[0]


def is_reserved(name):
    return stem(name).strip(" .").lower() in RESERVED


def guard(slug, action, renames):
    """Return (new_slug or None to skip, warning or None) for a slug that's reserved on Windows."""
    if not is_reserved(slug):
        return slug, None
    if action != "rename":
        return None, f"'{slug}' is a reserved Windows name (would break Git checkout on Windows) — skipped"
    new = renames.get(slug.lower()) or f"{slug}_"
    if is_reserved(new) or not RENAMED.match(new):
        return None, f"'{slug}': rename target '{new}' is not a safe name — skipped"
    return new, f"'{slug}' is a reserved Windows name — written as '{new}'"
