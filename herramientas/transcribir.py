"""Transcribe la voz de un audio o video con tiempos por palabra (Whisper local, sin internet después
de bajar el modelo). Sirve para armar un video sobre una narración: cada escena entra cuando se dice.

    ~/.local/share/magno/whisper/bin/python herramientas/transcribir.py narracion.mp4 [--modelo small]

Escribe `<archivo>.palabras` al lado (texto simple):
    frase 0.42 2.10 Si estás haciendo motion graphics con Claude
    palabra 0.42 0.71 Si
    palabra 0.71 1.02 estás
    …
Instalación (una vez): python3 -m venv ~/.local/share/magno/whisper && ~/.local/share/magno/whisper/bin/pip install faster-whisper
"""

import argparse
import subprocess
from pathlib import Path

import numpy as np

from faster_whisper import WhisperModel


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("archivo")
    ap.add_argument("--modelo", default="small")
    ap.add_argument("--idioma", default="es")
    a = ap.parse_args()
    modelo = WhisperModel(a.modelo, device="cpu", compute_type="int8")
    # Se decodifica con ffmpeg (el PyAV que trae faster-whisper choca con algunas versiones)
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", a.archivo, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                           capture_output=True, check=True).stdout
    audio = np.frombuffer(crudo, dtype=np.float32)
    partes, _ = modelo.transcribe(audio, language=a.idioma, word_timestamps=True, vad_filter=True)
    lineas = []
    for p in partes:
        lineas.append(f"frase {p.start:.2f} {p.end:.2f} {p.text.strip()}")
        for w in p.words or []:
            lineas.append(f"palabra {w.start:.2f} {w.end:.2f} {w.word.strip()}")
    salida = Path(a.archivo + ".palabras")
    salida.write_text("\n".join(lineas) + "\n")
    for l in lineas:
        if l.startswith("frase"):
            print(l)
    print(f"✓ {salida}")


if __name__ == "__main__":
    main()
