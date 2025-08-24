# extract_outlines_pypdf2.py
import json, sys
from PyPDF2 import PdfReader
from PyPDF2.generic import Destination

def walk(outlines, level=1, acc=None):
    if acc is None: acc = []
    for item in outlines:
        if isinstance(item, list):
            walk(item, level+1, acc)
        else:
            title = getattr(item, "title", str(item))
            page = None
            dest = getattr(item, "destination", None)
            if isinstance(dest, Destination):
                # PdfReader pages are 0-based; add 1
                page = dest.page.index + 1
            acc.append({"level": level, "title": title, "page": page})
    return acc

path = sys.argv[1]
reader = PdfReader(path)
out = walk(reader.outline)

for row in out:
    indent = "  " * (row["level"]-1)
    pg = f"(page {row['page']})" if row["page"] else "(page ?)"
    print(f"{indent}- {row['title']} {pg}")

with open(path + ".outlines.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
