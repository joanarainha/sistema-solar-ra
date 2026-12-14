"""Gera texturas equiretangulares procedurais para Terra, Marte e Saturno."""
import numpy as np
from PIL import Image
import sys

OUT = sys.argv[1]
W, H = 1024, 512
rng = np.random.default_rng(7)


def fbm(octaves=6, base=4, seed=0):
    r = np.random.default_rng(seed)
    acc = np.zeros((H, W), np.float32)
    amp, tot = 1.0, 0.0
    for o in range(octaves):
        gh, gw = base * 2 ** o // 2 + 2, base * 2 ** o + 2
        g = r.random((gh, gw)).astype(np.float32)
        g[:, -1] = g[:, 0]  # costura horizontal
        img = Image.fromarray((g * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)
        acc += amp * np.asarray(img, np.float32) / 255
        tot += amp
        amp *= 0.5
    return acc / tot


def lerp(a, b, t):
    t = t[..., None]
    return a * (1 - t) + b * t


def save(arr, name):
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(f"{OUT}/{name}")


lat = np.linspace(-1, 1, H)[:, None] * np.ones((1, W))

# --- Terra ---
n = fbm(7, 4, 1)
land = n > 0.52
ocean_deep, ocean_shallow = np.array([12, 45, 110.]), np.array([30, 110, 180.])
green, brown = np.array([50, 130, 60.]), np.array([150, 125, 80.])
o = lerp(ocean_deep, ocean_shallow, np.clip((n - 0.3) / 0.22, 0, 1))
d = fbm(5, 8, 2)
l = lerp(green, brown, np.clip((d - 0.4) * 2.5, 0, 1))
earth = np.where(land[..., None], l, o)
ice = np.abs(lat) > 0.9 + 0.06 * (fbm(4, 8, 3) - 0.5)
earth[ice] = [240, 245, 250]
clouds = np.clip((fbm(6, 6, 4) - 0.6) * 4, 0, 0.6)
earth = lerp(earth, np.array([255, 255, 255.]), clouds)
save(earth, "terra.png")

# --- Marte ---
n = fbm(7, 5, 11)
c1, c2, c3 = np.array([120, 50, 25.]), np.array([190, 90, 45.]), np.array([225, 150, 95.])
mars = lerp(c1, c2, np.clip(n * 1.6 - 0.3, 0, 1))
mars = lerp(mars, c3, np.clip((fbm(5, 10, 12) - 0.6) * 3, 0, 1))
cap = np.abs(lat) > 0.9
mars[cap] = [235, 225, 215]
save(mars, "marte.png")

# --- Saturno ---
y = np.linspace(0, 1, H)
wob = (fbm(4, 6, 21) - 0.5) * 0.02
bands = np.sin((y[:, None] + wob) * 60) * 0.5 + 0.5
bands2 = np.sin((y[:, None] + wob) * 23 + 1) * 0.5 + 0.5
s1, s2 = np.array([200, 170, 115.]), np.array([235, 215, 165.])
sat = lerp(s1, s2, bands * 0.6 + bands2 * 0.4)
sat = lerp(sat, np.array([170, 140, 95.]), np.clip(np.abs(lat) - 0.7, 0, 1) * 2)
save(sat, "saturno.png")

# --- Anel de Saturno (faixa radial, 512x16) ---
r = np.linspace(0, 1, 512)
alpha = (0.55 + 0.45 * np.sin(r * 70)) * (0.4 + 0.6 * np.sin(r * 9) ** 2)
alpha[(r > 0.62) & (r < 0.67)] = 0.05  # divisão de Cassini
col = lerp(np.array([[190, 165, 120.]]), np.array([[235, 220, 185.]]), (np.sin(r * 30) * 0.5 + 0.5)[None])[0]
ring = np.zeros((16, 512, 4))
ring[..., :3] = col[None]
ring[..., 3] = (alpha * 255)[None]
Image.fromarray(ring.astype(np.uint8), "RGBA").save(f"{OUT}/anel.png")
print("ok")
