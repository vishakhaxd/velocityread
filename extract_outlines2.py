# extract_outlines_pymupdf.py
import json, sys, fitz  # PyMuPDF

path = sys.argv[1]
doc = fitz.open(path)

# get_toc() returns [ [level, title, page1], ... ]
toc = doc.get_toc(simple=True)

# pretty print
for level, title, page in toc:
    print(f"{'  '*(level-1)}- {title}  (page {page})")

# also write JSON next to the PDF
out = [{"level": l, "title": t, "page": p} for l, t, p in toc]
with open(path + ".outlines.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
