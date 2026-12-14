"""Cartões-alvo (marcadores) para MindAR: um por planeta + folha A4 para imprimir."""
import numpy as np, cairocffi as cairo, sys, io
from PIL import Image

TEX, OUT, PRINT = sys.argv[1], sys.argv[2], sys.argv[3]
W, H = 800, 1100

DATA = {
    "terra": dict(title="TERRA", sub="O NOSSO PLANETA", n="03", color=(0.30, 0.65, 1.0),
                  facts=["Diâmetro: 12 742 km", "Dia: 24 h", "Luas: 1"], seed=1, ring=False),
    "marte": dict(title="MARTE", sub="O PLANETA VERMELHO", n="04", color=(1.0, 0.45, 0.25),
                  facts=["Diâmetro: 6 779 km", "Dia: 24 h 37 min", "Luas: 2"], seed=2, ring=False),
    "saturno": dict(title="SATURNO", sub="O SENHOR DOS ANÉIS", n="06", color=(1.0, 0.82, 0.45),
                    facts=["Diâmetro: 116 460 km", "Dia: 10 h 33 min", "Luas: 146"], seed=3, ring=True),
}


def planet_disk(tex, size, rot=0.6):
    t = np.asarray(Image.open(tex).convert("RGB"), np.float32)
    th, tw = t.shape[:2]
    y, x = np.mgrid[-1:1:size * 1j, -1:1:size * 1j]
    r2 = x ** 2 + y ** 2
    inside = r2 <= 1
    z = np.sqrt(np.clip(1 - r2, 0, 1))
    lon = (np.arctan2(x, z) + rot) / (2 * np.pi) % 1
    lat = np.arcsin(np.clip(-y, -1, 1)) / np.pi + 0.5
    px = (lon * (tw - 1)).astype(int); py = ((1 - lat) * (th - 1)).astype(int)
    col = t[py, px]
    light = np.clip(x * -0.5 + -y * 0.4 + z * 0.75, 0.08, 1)[..., None]
    col = col * light
    a = np.clip((1 - np.sqrt(r2)) * size * 0.5, 0, 1) * inside
    rgba = np.dstack([col, a * 255]).astype(np.uint8)
    return rgba


def to_surface(rgba):
    # cairo usa BGRA pré-multiplicado
    a = rgba[..., 3:4].astype(np.float32) / 255
    pm = (rgba[..., :3] * a).astype(np.uint8)
    bgra = np.dstack([pm[..., 2], pm[..., 1], pm[..., 0], rgba[..., 3]]).copy()
    h, w = bgra.shape[:2]
    return cairo.ImageSurface.create_for_data(bytearray(bgra.tobytes()), cairo.FORMAT_ARGB32, w, h, w * 4), bgra


def card(key):
    d = DATA[key]
    rng = np.random.default_rng(d["seed"])
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    # fundo
    g = cairo.LinearGradient(0, 0, W, H)
    g.add_color_stop_rgb(0, 0.03, 0.04, 0.12); g.add_color_stop_rgb(1, 0.08, 0.03, 0.16)
    c.set_source(g); c.paint()
    # estrelas
    for _ in range(900):
        x, y, r = rng.random() * W, rng.random() * H, rng.random() ** 3 * 3 + 0.4
        c.set_source_rgba(1, 1, 1, 0.4 + rng.random() * 0.6); c.arc(x, y, r, 0, 6.283); c.fill()
    # padrão geométrico único por cartão
    c.set_line_width(2)
    for _ in range(70):
        x, y, r = rng.random() * W, rng.random() * H, 12 + rng.random() * 30
        c.set_source_rgba(*d["color"], 0.18 + rng.random() * 0.3)
        if key == "terra":
            for k in range(6):
                a = k * 1.0472; c.line_to(x + r * np.cos(a), y + r * np.sin(a))
            c.close_path()
        elif key == "marte":
            c.move_to(x, y - r); c.line_to(x + r, y + r); c.line_to(x - r, y + r); c.close_path()
        else:
            c.rectangle(x - r / 2, y - r / 2, r, r * (0.4 + rng.random()))
        c.stroke()
    # constelação (única por cartão)
    pts = [(430 + rng.random() * 320, rng.random() * 230 + 760) for _ in range(6)]
    c.set_source_rgba(*d["color"], 0.8); c.set_line_width(2.5)
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
    for p in pts:
        c.arc(*p, 6, 0, 6.283); c.fill()
    # órbitas
    c.set_line_width(2)
    for i in range(int(rng.integers(2, 6))):
        c.set_source_rgba(*d["color"], 0.25 + 0.1 * i)
        c.save(); c.translate(W / 2, 470); c.rotate(d["seed"] * 0.5 - 1); c.scale(1, 0.35 + 0.05 * i)
        c.arc(0, 0, 250 + i * 32, 0, 6.283); c.restore(); c.stroke()
    # planeta
    size = 420
    surf, keep = to_surface(planet_disk(f"{TEX}/{key}.png", size, rot=d["seed"]))
    if d["ring"]:
        c.save(); c.translate(W / 2, 470); c.rotate(-0.35); c.scale(1, 0.28)
        for i in range(26):
            c.set_source_rgba(0.9, 0.8, 0.6, 0.25 + 0.5 * ((i * 7) % 5) / 5); c.set_line_width(6)
            c.arc(0, 0, 250 + i * 6, 3.3, 6.12) if False else c.arc(0, 0, 250 + i * 6, 0, 6.283)
            c.stroke()
        c.restore()
    c.set_source_surface(surf, W / 2 - size / 2, 470 - size / 2); c.paint()
    if d["ring"]:  # parte da frente do anel
        c.save(); c.translate(W / 2, 470); c.rotate(-0.35); c.scale(1, 0.28)
        for i in range(26):
            c.set_source_rgba(0.95, 0.85, 0.65, 0.3 + 0.5 * ((i * 7) % 5) / 5); c.set_line_width(6)
            c.arc(0, 0, 250 + i * 6, 0.05, 3.09); c.stroke()
        c.restore()
    # textos (tipografia diferente por cartão para não se confundirem)
    font = {"terra": "DejaVu Sans", "marte": "DejaVu Serif", "saturno": "DejaVu Sans Mono"}[key]
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ty = {"terra": 175, "marte": 175, "saturno": 175}[key]
    c.set_source_rgb(*d["color"]); c.set_font_size(34); c.move_to(48, 80); c.show_text(d["n"])
    c.set_source_rgb(*[min(1, v * 0.5 + 0.55) for v in d["color"]]); c.set_font_size(96 if key != "saturno" else 84)
    c.move_to(48, ty); c.show_text(d["title"])
    c.set_source_rgb(*d["color"]); c.set_font_size(30); c.move_to(52, 222); c.show_text(d["sub"])
    # luas (ilustração própria, no lugar dos dados)
    for i in range(min(int(d["facts"][2].split()[-1]), 9)):
        mx, my, mr = 70 + rng.random() * 300, 780 + rng.random() * 200, 10 + rng.random() * 22
        c.set_source_rgba(0.85, 0.85, 0.9, 0.9); c.arc(mx, my, mr, 0, 6.283); c.fill()
        c.set_source_rgba(0.4, 0.4, 0.5, 0.9); c.arc(mx + mr * 0.3, my - mr * 0.2, mr * 0.35, 0, 6.283); c.fill()
    # código de barras de pontos único
    for i in range(40):
        if rng.random() > 0.45:
            c.set_source_rgb(*d["color"]); c.rectangle(52 + i * 17, 1030, 11, 30 + rng.random() * 25); c.fill()
    # moldura
    c.set_source_rgb(*d["color"]); c.set_line_width(10); c.rectangle(5, 5, W - 10, H - 10); c.stroke()
    buf = io.BytesIO(); s.write_to_png(buf)
    im = Image.open(buf).convert("RGB")
    im.save(f"{OUT}/{key}.png")
    return im


ims = [card(k) for k in DATA]

# Folha A4 horizontal com os 3 cartões (PDF para imprimir)
A4W, A4H = 3508, 2480  # 300 dpi
sheet = Image.new("RGB", (A4W, A4H), "white")
cw = 1050; ch = int(cw * H / W)
gap = (A4W - 3 * cw) // 4
for i, im in enumerate(ims):
    sheet.paste(im.resize((cw, ch), Image.LANCZOS), (gap + i * (cw + gap), (A4H - ch) // 2))
sheet.save(f"{PRINT}/cartoes_para_imprimir.pdf", resolution=300)
print("ok")
