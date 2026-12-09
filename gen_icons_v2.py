"""Ícone novo e exclusivo do Ilustre Manutenção: escudo laranja com check,
sobre fundo preto arredondado. Só stdlib (PNG/ICO gerados à mão)."""
import struct, zlib, os, math

ROOT = os.path.dirname(os.path.abspath(__file__))
BLACK = (11, 11, 11, 255)
OFF = (246, 244, 239, 255)
ORANGE_TOP = (255, 132, 26, 255)
ORANGE_BOT = (222, 80, 0, 255)
TRANSPARENT = (0, 0, 0, 0)
SHIELD = [(0.50, 0.16), (0.73, 0.25), (0.73, 0.50), (0.67, 0.69),
          (0.50, 0.84), (0.33, 0.69), (0.27, 0.50), (0.27, 0.25)]
CHECK = [((0.395, 0.515), (0.475, 0.615)), ((0.475, 0.615), (0.635, 0.395))]

def in_poly(x, y, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            inside = not inside
    return inside

def dist_seg(x, y, a, b):
    ax, ay = a; bx, by = b
    dx, dy = bx - ax, by - ay
    L2 = dx * dx + dy * dy or 1e-9
    t = max(0.0, min(1.0, ((x - ax) * dx + (y - ay) * dy) / L2))
    px, py = ax + t * dx, ay + t * dy
    return math.hypot(x - px, y - py)

def sample(u, v):
    r = 0.176
    qx = min(max(u, r), 1 - r); qy = min(max(v, r), 1 - r)
    if (u - qx) ** 2 + (v - qy) ** 2 > r * r:
        return TRANSPARENT
    # brilho diagonal sutil no fundo
    shade = int(11 + 10 * max(0.0, (0.85 - u) * (0.75 - v)))
    bg = (shade, shade, shade, 255)
    border = [(0.5 + (x - 0.5) * 1.075, 0.5 + (y - 0.5) * 1.075) for x, y in SHIELD]
    if in_poly(u, v, border):
        if in_poly(u, v, SHIELD):
            t = min(1.0, max(0.0, (v - 0.16) / 0.68))
            px = tuple(int(ORANGE_TOP[i] + (ORANGE_BOT[i] - ORANGE_TOP[i]) * t) for i in range(3))
            return px + (255,)
        return OFF
    # check off-white
    half = 0.042
    for a, b in CHECK:
        if dist_seg(u, v, a, b) <= half:
            return OFF
    # faísca laranja (canto superior direito)
    cx, cy, s = 0.745, 0.255, 0.045
    if abs(u - cx) + abs(v - cy) <= s and abs(u - cx) * abs(v - cy) <= s * s * 0.18:
        return ORANGE_TOP
    return bg if in_poly(u, v, border) is False and (0.27 <= u <= 0.73 and 0.16 <= v <= 0.84) else bg

def render(size):
    ss = 3 if size <= 256 else 2
    big = size * ss
    rows = []
    for y in range(big):
        row = bytearray(); row.append(0)
        v = (y + 0.5) / big
        for x in range(big):
            u = (x + 0.5) / big
            row.extend(sample(u, v))
        rows.append(bytes(row))
    if ss == 1:
        return b"".join(rows)
    # média dos subpixels
    # reconstrói pixels
    pix = []
    for y in range(big):
        r = rows[y][1:]
        pix.append([tuple(r[i:i+4]) for i in range(0, len(r), 4)])
    out_rows = []
    for y in range(size):
        row = bytearray(); row.append(0)
        for x in range(size):
            acc = [0, 0, 0, 0]
            for dy in range(ss):
                for dx in range(ss):
                    p = pix[y * ss + dy][x * ss + dx]
                    for i in range(4): acc[i] += p[i]
            n = ss * ss
            row.extend(acc[i] // n for i in range(4))
        out_rows.append(bytes(row))
    return b"".join(out_rows)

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
    out = struct.pack("<HHH", 0, 1, len(pngs)); offset = 6 + 16 * len(pngs)
    entries = b""; body = b""
    for s, data in pngs:
        w = 0 if s >= 256 else s
        entries += struct.pack("<BBBBHHII", w, w, 0, 0, 1, 32, len(data), offset)
        body += data; offset += len(data)
    return out + entries + body

def save(path, data):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "wb") as f: f.write(data)
    print("OK", path, len(data))

save("resources/icon.png", png_bytes(1024))
save("src/renderer/src/assets/logo.png", png_bytes(1024))
save("logo.png", png_bytes(1024))
save("resources/icon.ico", ico_bytes([16, 24, 32, 48, 64, 128, 256]))
for s in (512, 256, 128, 64, 48, 32, 16):
    save(f"resources/icons/{s}x{s}.png", png_bytes(s))
for s in (16, 20, 24, 28, 32, 36, 40, 48):
    save(f"resources/icons/tray/{s}x{s}.png", png_bytes(s))
print("done - icone v2 gerado")
