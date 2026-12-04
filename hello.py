from pathlib import Path

from docling.document_converter import DocumentConverter

src = "rc-upload-1794969785974-2567_1. WHLOAMain ConSigned.pdf"

converter = DocumentConverter()
result = converter.convert(src)
doc = result.document

out = Path("out") / Path(src).stem  # mỗi file một thư mục: out/<tên file không đuôi>/
out.mkdir(parents=True, exist_ok=True)

# 1. Markdown
(out / "result.md").write_text(doc.export_to_markdown(), encoding="utf-8")

# 2. Các khối mà layout nhận ra: số trang, loại, 60 ký tự đầu
with open(out / "blocks.txt", "w", encoding="utf-8") as f:
    for item, level in doc.iterate_items(traverse_pictures=True):
        page = item.prov[0].page_no if item.prov else "?"
        print(page, item.label.value, repr(getattr(item, "text", "")[:60]), file=f)

print(f"Xong, xem trong thư mục {out}/")
