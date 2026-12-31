"""Gerador de PDF válido sem biblioteca externa (texto, multipágina)."""
import textwrap

PAGE_W, PAGE_H, MARGIN, LEADING = 595, 842, 48, 14


def _esc(text: str) -> str:
    return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def _latin(text: str) -> bytes:
    return text.encode("latin-1", "replace")


def build_pdf(title: str, lines: list[str]) -> bytes:
    """lines: texto puro; linhas começando com '# ' viram título de seção."""
    wrapped: list[tuple[str, int, bool]] = [(title, 16, True), ("", 11, False)]
    for line in lines:
        if line.startswith("# "):
            wrapped.append(("", 11, False))
            wrapped.append((line[2:], 13, True))
        elif line == "":
            wrapped.append(("", 11, False))
        else:
            for chunk in textwrap.wrap(line, width=96) or [""]:
                wrapped.append((chunk, 10, False))
    per_page = int((PAGE_H - 2 * MARGIN) / LEADING)
    pages = [wrapped[i:i + per_page] for i in range(0, len(wrapped), per_page)] or [[]]

    objects: list[bytes] = []
    # 1 catálogo, 2 páginas, 3 fonte normal, 4 fonte negrito; páginas a partir de 5.
    page_ids = [5 + 2 * i for i in range(len(pages))]
    kids = " ".join(f"{pid} 0 R" for pid in page_ids)
    objects.append(b"<< /Type /Catalog /Pages 2 0 R >>")
    objects.append(f"<< /Type /Pages /Kids [{kids}] /Count {len(pages)} >>".encode())
    objects.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>")
    objects.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>")
    for idx, page_lines in enumerate(pages):
        content_id = page_ids[idx] + 1
        objects.append(
            (f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {PAGE_W} {PAGE_H}] "
             f"/Contents {content_id} 0 R /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> >>").encode())
        stream = [b"BT", f"{MARGIN} {PAGE_H - MARGIN} Td".encode()]
        first = True
        for text, size, bold in page_lines:
            font = b"/F2" if bold else b"/F1"
            if not first:
                stream.append(f"0 -{LEADING} Td".encode())
            first = False
            stream.append(font + f" {size} Tf".encode())
            if text:
                stream.append(b"(" + _latin(_esc(text)) + b") Tj")
        stream.append(b"ET")
        body = b"\n".join(stream)
        objects.append(b"<< /Length " + str(len(body)).encode() + b" >>\nstream\n" + body + b"\nendstream")

    out = bytearray(b"%PDF-1.4\n")
    offsets = []
    for num, obj in enumerate(objects, start=1):
        offsets.append(len(out))
        out += f"{num} 0 obj\n".encode() + obj + b"\nendobj\n"
    xref_pos = len(out)
    out += f"xref\n0 {len(objects) + 1}\n".encode()
    out += b"0000000000 65535 f \n"
    for off in offsets:
        out += f"{off:010d} 00000 n \n".encode()
    out += (f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\n"
            f"startxref\n{xref_pos}\n%%EOF\n").encode()
    return bytes(out)
