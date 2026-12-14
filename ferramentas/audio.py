"""Sons ambiente (estilo 'sonificação') para cada planeta, 20 s, em loop."""
import numpy as np, wave, sys
SR, DUR = 44100, 20.0
t = np.arange(int(SR * DUR)) / SR
rng = np.random.default_rng(3)
OUT = sys.argv[1]


def noise_lp(alpha):
    n = rng.standard_normal(t.size).astype(np.float32)
    out = np.empty_like(n); acc = 0.0
    # filtro passa-baixo simples (vetorizado por blocos via scipy seria melhor; usa lfilter)
    from scipy.signal import lfilter
    return lfilter([alpha], [1, alpha - 1], n)


def fade(x):
    f = int(SR * 1.5)
    env = np.ones_like(x); env[:f] = np.linspace(0, 1, f); env[-f:] = np.linspace(1, 0, f)
    return x * env


def save(x, name):
    x = fade(x); x = x / np.max(np.abs(x)) * 0.8
    with wave.open(f"{OUT}/{name}.wav", "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


lfo = lambda f, d=1: 1 + d * np.sin(2 * np.pi * f * t)
# Terra: acorde suave + "oceano"
terra = sum(np.sin(2 * np.pi * f * t) * a for f, a in [(220, .3), (277.2, .2), (329.6, .2), (440, .08)]) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.1 * t))
terra += noise_lp(0.02) * 3 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.12 * t))
save(terra, "terra")
# Marte: vento grave e frio
marte = noise_lp(0.01) * 6 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * t + 1))
marte += np.sin(2 * np.pi * 73 * t) * 0.15 * lfo(0.05, .5)
save(marte, "marte")
# Saturno: drone profundo com brilho
sat = sum(np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * .2 * t)) * a for f, a in [(55, .4), (82.4, .25), (110, .2)])
sat += np.sin(2 * np.pi * 880 * t) * 0.05 * (np.sin(2 * np.pi * 0.25 * t) ** 8)
save(sat, "saturno")
print("ok")
