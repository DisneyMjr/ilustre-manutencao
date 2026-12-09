"""Gera ícones PNG/ICO da Ilustre (símbolo oficial: bloco laranja + barra off-white sobre preto). Só stdlib."""
import struct, zlib, os

ROOT = os.path.dirname(os.path.abspath(__file__))
BLACK = (11, 11, 11, 255)
ORANGE = (255, 106, 0, 255)
OFF = (246, 244, 239, 255)
TRANSPARENT = (0, 0, 0, 0)

def render(size):
    # retângulo arredondado + símbolo proporcional (mesma geometria p/ todos os tamanhos)
    r = size * 0.176
    x0, x1 = size * 0.322, size * 0.678
    y0, y1 = size * 0.234, size * 0.412
    y2, y3 = size * 0.459, size * 0.773
    rows = []
    for y in range(size):
        row = bytearray()
        row.append(0)
        cy = y + 0.5
        for x in range(size):
            cx = x + 0.5
            # dentro do retângulo arredondado?
            qx = min(max(cx, r), size - r)
            qy = min(max(cy, r), size - r)
            inside = (cx - qx) ** 2 + (cy - qy) ** 2 <= r * r
            if not inside:
                px = TRANSPARENT
            elif y0 <= cy <= y1 and x0 <= cx <= x1:
                px = ORANGE
            elif y2 <= cy <= y3 and x0 <= cx <= x1:
                px = OFF
            else:
                px = BLACK
            row.extend(px)
        rows.append(bytes(row))
    return b"".join(rows)

def png_bytes(size):
    raw = render(size)
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    ihdr = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))

def ico_bytes(sizes):
    pngs = [(s, png_bytes(s)) for s in sizes]
    out = struct.pack("<HHH", 0, 1, len(pngs))
    offset = 6 + 16 * len(pngs)
    entries = b""
    body = b""
    for s, data in pngs:
        w = 0 if s >= 256 else s
        entries += struct.pack("<BBBBHHII", w, w, 0, 0, 1, 32, len(data), offset)
        body += data
        offset += len(data)
    return out + entries + body

def save(path, data):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "wb") as f:
        f.write(data)
    print("OK", path, len(data))

save("resources/icon.png", png_bytes(1024))
save("src/renderer/src/assets/logo.png", png_bytes(1024))
save("resources/icon.ico", ico_bytes([16, 24, 32, 48, 64, 128, 256]))
for s in (512, 256, 128, 64, 48, 32, 16):
    save(f"resources/icons/{s}x{s}.png", png_bytes(s))
for s in (16, 20, 24, 28, 32, 36, 40, 48):
    save(f"resources/icons/tray/{s}x{s}.png", png_bytes(s))
print("done")
