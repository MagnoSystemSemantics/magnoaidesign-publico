"""El ritmo de una pista: pulso (BPM), cada golpe, el primero de cada compás, los golpes más
fuertes y los cambios de energía. Escribe `<audio>.ritmo` al lado del audio (texto simple) para
armar el montaje sobre la música; `magnoaidesign linea-tiempo` lo lee y avisa de lo que no cae en ella.
Sin dependencias (solo ffmpeg para decodificar).

    python3 herramientas/ritmo.py pista.ogg [--desde 12.5] [--segundos 45]

Formato de .ritmo (tiempos en segundos desde --desde, o sea desde el 0 del video):
    bpm 92.3
    pulso 0.650
    golpe 0.412 0.83        ← cada golpe del pulso y su fuerza (0–1)
    compas 0.412            ← primer tiempo de cada compás de 4
    acento 3.106 1.00       ← los golpes más fuertes
    cambio 14.62 sube       ← la energía sube o baja (entra o sale la batería, etc.)
"""

import argparse
import array
import math
import subprocess
from pathlib import Path

SR = 11025
HOP = 128
FPS = SR / HOP


def decodificar(ruta, desde, segundos):
    cmd = ["ffmpeg", "-loglevel", "error", "-ss", str(desde), "-t", str(segundos), "-i", str(ruta), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"]
    datos = subprocess.run(cmd, capture_output=True, check=True).stdout
    x = array.array("h")
    x.frombytes(datos)
    return x


def envolvente(x):
    """Energía en ventanas de HOP y su subida (onset): donde «golpea» algo."""
    energia = []
    for i in range(0, len(x) - HOP, HOP):
        s = 0
        for v in x[i:i + HOP]:
            s += v * v
        energia.append(math.log1p(s / HOP))
    subida = [0.0] + [max(0.0, energia[i] - energia[i - 1]) for i in range(1, len(energia))]
    return energia, subida


def autocorr(o, lag):
    return sum(o[i] * o[i + lag] for i in range(len(o) - lag))


def analizar(ruta, desde, segundos):
    x = decodificar(ruta, desde, segundos)
    energia, o = envolvente(x)
    media = sum(o) / len(o)
    oc = [v - media for v in o]
    # Pulso: el retardo que mejor se repite (también se mira el doble, para no elegir la mitad)
    candidatos = {}
    for bpm in range(60, 181):
        lag = FPS * 60 / bpm
        candidatos[bpm] = autocorr(oc, round(lag)) + 0.5 * autocorr(oc, round(2 * lag))
    bpm = max(candidatos, key=candidatos.get)
    # Afinar el bpm con décimas
    finos = {b / 10: autocorr(oc, round(FPS * 600 / b)) for b in range(bpm * 10 - 9, bpm * 10 + 10)}
    bpm = max(finos, key=finos.get)
    periodo = FPS * 60 / bpm
    # Fase: dónde caen los golpes
    fase = max(range(int(periodo)), key=lambda p: sum(o[int(p + k * periodo)] for k in range(int((len(o) - p) / periodo))))
    golpes = []
    k = 0
    while True:
        c = fase + k * periodo
        if c >= len(o) - 1:
            break
        # Se ajusta cada golpe al pico real más cercano (±35 ms)
        r = int(0.035 * FPS)
        lo, hi = max(0, int(c) - r), min(len(o), int(c) + r + 1)
        pico = max(range(lo, hi), key=lambda i: o[i])
        golpes.append((pico / FPS, o[pico]))
        k += 1
    maxo = max(v for _, v in golpes) or 1.0
    golpes = [(t, v / maxo) for t, v in golpes]
    # Compás de 4: el desfase cuyo primer tiempo suena más fuerte
    desf = max(range(4), key=lambda d: sum(v for i, (_, v) in enumerate(golpes) if i % 4 == d))
    compases = [t for i, (t, _) in enumerate(golpes) if i % 4 == desf]
    # Acentos: los picos de onset más altos, separados al menos medio pulso
    picos = sorted(((o[i], i) for i in range(1, len(o) - 1) if o[i] >= o[i - 1] and o[i] >= o[i + 1]), reverse=True)
    acentos = []
    for v, i in picos:
        t = i / FPS
        if all(abs(t - a) > 0.5 * periodo / FPS for a, _ in acentos):
            acentos.append((t, v))
        if len(acentos) >= max(6, int(len(golpes) / 6)):
            break
    acentos.sort()
    maxa = max(v for _, v in acentos) or 1.0
    # Cambios de energía: promedio por compás contra los dos anteriores
    por_compas = []
    for a, b in zip(compases, compases[1:]):
        seg = energia[int(a * FPS):int(b * FPS)]
        por_compas.append((a, sum(seg) / max(1, len(seg))))
    cambios = []
    for i in range(2, len(por_compas)):
        antes = (por_compas[i - 1][1] + por_compas[i - 2][1]) / 2
        d = por_compas[i][1] - antes
        if abs(d) > 0.6:
            cambios.append((por_compas[i][0], "sube" if d > 0 else "baja"))
    return bpm, 60 / bpm, golpes, compases, [(t, v / maxa) for t, v in acentos], cambios


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("audio", type=Path)
    ap.add_argument("--desde", type=float, default=0.0)
    ap.add_argument("--segundos", type=float, default=60.0)
    ap.add_argument("--salida", type=Path)
    a = ap.parse_args()
    bpm, pulso, golpes, compases, acentos, cambios = analizar(a.audio, a.desde, a.segundos)
    salida = a.salida or a.audio.with_suffix(a.audio.suffix + ".ritmo")
    lineas = [f"# {a.audio.name} desde {a.desde} s", f"bpm {bpm:.1f}", f"pulso {pulso:.3f}"]
    lineas += [f"golpe {t:.3f} {v:.2f}" for t, v in golpes]
    lineas += [f"compas {t:.3f}" for t in compases]
    lineas += [f"acento {t:.3f} {v:.2f}" for t, v in acentos]
    lineas += [f"cambio {t:.2f} {c}" for t, c in cambios]
    salida.write_text("\n".join(lineas) + "\n")
    print(f"✓ {salida} · {bpm:.1f} BPM (pulso {pulso:.3f} s) · {len(golpes)} golpes · {len(compases)} compases · {len(acentos)} acentos")
    print("  primeros compases:", " ".join(f"{t:.2f}" for t in compases[:8]))
    print("  acentos:", " ".join(f"{t:.2f}" for t, _ in acentos[:10]))
    print("  cambios:", " ".join(f"{t:.1f}{'↑' if c == 'sube' else '↓'}" for t, c in cambios) or "—")
