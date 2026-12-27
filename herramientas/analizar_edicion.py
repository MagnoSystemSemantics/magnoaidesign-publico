"""Mide cómo está editado y animado un video hecho por personas, para aprender de él con números y no con
impresiones: cortes y duración de cada plano, cuánto se mueve la imagen (y cuántos cuadros quedan quietos),
brillo y paleta. Deja una hoja de cuadros (uno por plano y algunos de relleno) para mirarla.

    ~/.local/share/magno/whisper/bin/python herramientas/analizar_edicion.py video.mp4 [--hoja hoja.png]

Imprime un resumen y escribe `<video>.edicion` (texto) con los cortes y el movimiento por segundo.
"""

import argparse
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

W, H = 72, 128


def cuadros(ruta, fps):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", ruta, "-vf", f"fps={fps},scale={W}:{H}", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(np.float32)


def paleta(fr, n=6):
    """Colores dominantes (cuantizando a 4 bits por canal y contando)."""
    px = (fr.reshape(-1, 3) // 32).astype(int)
    claves, cuentas = np.unique(px[:, 0] * 64 + px[:, 1] * 8 + px[:, 2], return_counts=True)
    orden = np.argsort(-cuentas)[:n]
    out = []
    for k in orden:
        r, g, b = (claves[k] // 64) * 32 + 16, ((claves[k] // 8) % 8) * 32 + 16, (claves[k] % 8) * 32 + 16
        out.append((f"#{r:02x}{g:02x}{b:02x}", cuentas[k] / len(px)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--hoja")
    ap.add_argument("--fps", type=float, default=24)
    a = ap.parse_args()
    fr = cuadros(a.video, a.fps)
    gris = fr.mean(axis=3)
    dif = np.abs(np.diff(gris, axis=0)).mean(axis=(1, 2))
    # corte: un salto grande frente a los cuadros vecinos (no un movimiento sostenido)
    cortes = []
    for i in range(1, len(dif) - 1):
        vecino = np.median(dif[max(0, i - 6):i + 6])
        if dif[i] > 18 and dif[i] > 3 * max(vecino, 2):
            if not cortes or i - cortes[-1] > 3:
                cortes.append(i)
    dur = len(fr) / a.fps
    tiempos = [(c + 1) / a.fps for c in cortes]
    planos = np.diff([0.0] + tiempos + [dur])
    quietos = float((dif < 0.4).mean())
    seg = [float(dif[int(s * a.fps):int((s + 1) * a.fps)].mean()) for s in range(int(dur))]
    pal = paleta(fr[::max(1, len(fr) // 40)])
    brillo = float(gris.mean())
    print(f"{Path(a.video).name}: {dur:.1f} s · {len(cortes)} cortes · plano medio {planos.mean():.2f} s "
          f"(mín {planos.min():.2f}, máx {planos.max():.2f}) · quietos {quietos * 100:.0f} % · movimiento medio {dif.mean():.1f} · brillo {brillo:.0f}")
    print("  paleta: " + "  ".join(f"{c} {p * 100:.0f}%" for c, p in pal))
    print("  cortes: " + " ".join(f"{t:.2f}" for t in tiempos))
    print("  movimiento por segundo: " + " ".join(f"{m:.0f}" for m in seg))
    Path(a.video + ".edicion").write_text(
        f"duracion {dur:.2f}\n" + "".join(f"corte {t:.3f}\n" for t in tiempos)
        + "".join(f"movimiento {i} {m:.2f}\n" for i, m in enumerate(seg))
        + "".join(f"color {c} {p:.3f}\n" for c, p in pal))
    # hoja: un cuadro a mitad de cada plano (máx. 24) y su tiempo
    if a.hoja:
        bordes = [0.0] + tiempos + [dur]
        medios = [(bordes[i] + bordes[i + 1]) / 2 for i in range(len(bordes) - 1)]
        if len(medios) < 12:
            medios = sorted(set(medios + list(np.linspace(0.2, dur - 0.2, 12 - len(medios)))))
        medios = medios[:24]
        tw, th = 160, 284
        cols = 8
        filas = (len(medios) + cols - 1) // cols
        hoja = Image.new("RGB", (cols * tw, filas * (th + 18)), "white")
        d = ImageDraw.Draw(hoja)
        for k, t in enumerate(medios):
            png = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", a.video, "-frames:v", "1", "-vf",
                                  f"scale={tw}:{th}", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
            if png:
                from io import BytesIO
                hoja.paste(Image.open(BytesIO(png)).convert("RGB"), ((k % cols) * tw, (k // cols) * (th + 18)))
            d.text(((k % cols) * tw + 4, (k // cols) * (th + 18) + th + 2), f"{t:.1f}s", fill="black")
        hoja.save(a.hoja)
        print(f"  hoja → {a.hoja}")


if __name__ == "__main__":
    main()
