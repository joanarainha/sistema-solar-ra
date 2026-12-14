"""Cria planetas em GLB (esfera com UV + textura; Saturno com anel)."""
import numpy as np
import trimesh
from trimesh.visual import TextureVisuals
from trimesh.visual.material import PBRMaterial
from PIL import Image
import sys

TEX, OUT = sys.argv[1], sys.argv[2]


def sphere(radius=1.0, seg=64, rings=32):
    v, uv, f = [], [], []
    for i in range(rings + 1):
        th = np.pi * i / rings
        for j in range(seg + 1):
            ph = 2 * np.pi * j / seg
            v.append([radius * np.sin(th) * np.cos(ph), radius * np.cos(th), -radius * np.sin(th) * np.sin(ph)])
            uv.append([j / seg, 1 - i / rings])
    for i in range(rings):
        for j in range(seg):
            a = i * (seg + 1) + j
            b = a + seg + 1
            f += [[a, b, a + 1], [a + 1, b, b + 1]]
    return np.array(v), np.array(uv), np.array(f)


def ring(r_in=1.3, r_out=2.3, seg=128):
    v, uv, f = [], [], []
    for j in range(seg + 1):
        ph = 2 * np.pi * j / seg
        for k, r in enumerate((r_in, r_out)):
            v.append([r * np.cos(ph), 0, r * np.sin(ph)])
            uv.append([k, 0.5])
    for j in range(seg):
        a = 2 * j
        f += [[a, a + 1, a + 2], [a + 1, a + 3, a + 2]]
    v, uv, f = np.array(v), np.array(uv), np.array(f)
    # duas faces (frente e verso)
    f2 = f[:, ::-1]
    return v, uv, np.vstack([f, f2])


def mesh(v, uv, f, img, alpha=False):
    mat = PBRMaterial(baseColorTexture=Image.open(img), metallicFactor=0.0, roughnessFactor=0.9,
                      alphaMode="BLEND" if alpha else "OPAQUE", doubleSided=alpha)
    return trimesh.Trimesh(vertices=v, faces=f, visual=TextureVisuals(uv=uv, material=mat), process=False)


for name in ("terra", "marte"):
    m = mesh(*sphere(), f"{TEX}/{name}.png")
    trimesh.Scene(m).export(f"{OUT}/{name}.glb")

sc = trimesh.Scene()
sc.add_geometry(mesh(*sphere(), f"{TEX}/saturno.png"), node_name="planeta")
sc.add_geometry(mesh(*ring(), f"{TEX}/anel.png", alpha=True), node_name="anel")
sc.export(f"{OUT}/saturno.glb")
print("ok")
