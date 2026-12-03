"""Leitura de transcrição com tempo por palavra (ou por trecho).

Aceita:
- JSON do Whisper/faster-whisper/arckhevox: {"segments":[{"start","end","text","words":[{"word","start","end"}]}]}
- lista JSON de palavras: [{"word"|"text", "start", "end"}]
- SRT ou VTT (tempo por trecho; as palavras recebem tempo repartido dentro do trecho)

Tudo vira uma lista de Palavra(texto, ini, fim) em segundos.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Palavra:
    texto: str
    ini: float
    fim: float


_TEMPO = re.compile(r"(?:(\d+):)?(\d{1,2}):(\d{2})[.,](\d{1,3})")


def _seg(t: str) -> float:
    m = _TEMPO.search(t)
    if not m:
        raise ValueError(f"tempo inválido: {t!r}")
    h, mi, s, ms = m.groups()
    return int(h or 0) * 3600 + int(mi) * 60 + int(s) + int(ms.ljust(3, "0")) / 1000


def _repartir(texto: str, ini: float, fim: float) -> list[Palavra]:
    toks = texto.split()
    if not toks:
        return []
    passo = (fim - ini) / len(toks)
    return [Palavra(t, round(ini + i * passo, 3), round(ini + (i + 1) * passo, 3)) for i, t in enumerate(toks)]


def _legenda(txt: str) -> list[Palavra]:
    out: list[Palavra] = []
    for bloco in re.split(r"\n\s*\n", txt.replace("\r", "")):
        linhas = [l for l in bloco.strip().split("\n") if l.strip()]
        for i, l in enumerate(linhas):
            if "-->" in l:
                a, b = l.split("-->")
                texto = " ".join(linhas[i + 1:])
                texto = re.sub(r"<[^>]+>", "", texto)
                out += _repartir(texto, _seg(a), _seg(b))
                break
    return out


def _json(dados) -> list[Palavra]:
    if isinstance(dados, dict):
        segs = dados.get("segments") or dados.get("segmentos") or []
        out: list[Palavra] = []
        for s in segs:
            ws = s.get("words") or s.get("palavras")
            if ws:
                out += _json(ws)
            else:
                out += _repartir(s.get("text", ""), float(s["start"]), float(s["end"]))
        if not segs and "words" in dados:
            out = _json(dados["words"])
        return out
    out = []
    for w in dados:
        t = (w.get("word") or w.get("text") or w.get("palavra") or "").strip()
        if t:
            out.append(Palavra(t, float(w["start"]), float(w["end"])))
    return out


def ler(caminho: str | Path) -> list[Palavra]:
    p = Path(caminho)
    txt = p.read_text(encoding="utf-8")
    if p.suffix.lower() == ".json":
        return _json(json.loads(txt))
    return _legenda(txt)


def normal(t: str) -> str:
    """minúsculas, sem pontuação nas pontas (para comparar palavras)."""
    return re.sub(r"^\W+|\W+$", "", t.lower())


def hms(s: float) -> str:
    m, s = divmod(max(0.0, s), 60)
    return f"{int(m):02d}:{s:05.2f}"
