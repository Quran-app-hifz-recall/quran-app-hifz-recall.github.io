"""Copy docs/ into the folder given, with the "app has moved" notice switched on.

The copy is published at the app's old address so people can still save a backup there.
Usage: python src/build_old_site.py <output folder>   (run after build.py)
"""
import hashlib, os, re, shutil, sys

SRC = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(os.path.dirname(SRC), "docs")
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for name in os.listdir(DOCS):
    if name not in ("index.html", "sw.js"):
        shutil.copyfile(os.path.join(DOCS, name), os.path.join(out, name))
index = open(os.path.join(DOCS, "index.html"), encoding="utf8").read()
assert "const MOVED = false;" in index
index = index.replace("const MOVED = false;", "const MOVED = true;", 1)
open(os.path.join(out, "index.html"), "w", encoding="utf8", newline="\n").write(index)
version = hashlib.sha256(index.encode("utf8")).hexdigest()[:12]
sw = re.sub(r"const VERSION = '[^']*'", f"const VERSION = '{version}'", open(os.path.join(DOCS, "sw.js"), encoding="utf8").read())
open(os.path.join(out, "sw.js"), "w", encoding="utf8", newline="\n").write(sw)
print("old site written to", out, "version", version)
