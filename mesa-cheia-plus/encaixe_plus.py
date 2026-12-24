"""Soma pecas a um arranjo pronto do mesa.py, na MESMA placa (`melhorar`).

Usa a busca por sobreposicao do Plateful 1.3.18 (MIT, ver motor_plateful/LICENSE), com borda separada da folga,
zonas proibidas da A1 e conferencia independente do resultado. Nao encaixa do zero: isso continua no mesa.py.
Nunca grava em modelo ou projeto.
"""
import random, sys, time
from pathlib import Path
from shapely import affinity
from shapely.geometry import box
from shapely.ops import unary_union
sys.path.insert(0, str(Path(__file__).resolve().parent))
from motor_plateful.model import Part, PlateSpec
from motor_plateful.algos.overlap import _Search, _crop, _finish
from motor_plateful.pack import TIGHT, Engine

MESAS = {  # largura, profundidade, zonas proibidas (x0, y0, x1, y1), do relatorio "Mesa cheia" de 19/12/2026
    "A1": (256.0, 256.0, [(226, 224, 256, 256), (103, 0, 158, 3)]),
    "C5": (256.0, 256.0, []),
}


def contorno(stl):
    import numpy as np, trimesh
    from motor_plateful.footprint import silhouette
    m = trimesh.load(stl, force="mesh")
    return silhouette(np.asarray(m.vertices), np.asarray(m.faces), np.eye(4))


def conferir(formas, mesa, folga, borda, tol=1e-3):
    """Regras refeitas do zero com Shapely, sem usar o validador do motor. Lista vazia = aprovado."""
    w, d, zonas = MESAS[mesa]
    erros = []
    for i, g in enumerate(formas):
        x0, y0, x1, y1 = g.bounds
        if min(x0, y0, w - x1, d - y1) < borda - tol:
            erros.append(f"peca {i + 1} fora da borda")
        for z in zonas:
            if g.distance(box(*z)) < borda - tol:
                erros.append(f"peca {i + 1} na zona {z}")
        for j in range(i):
            if g.distance(formas[j]) < folga - tol:
                erros.append(f"pecas {j + 1} e {i + 1} a {g.distance(formas[j]):.2f} mm")
    return erros


def _mesa_do_motor(mesa, folga, borda):
    """A area util no referencial do motor, que exige folga/2 da borda: cresce m para sobrar exatamente `borda`."""
    w, d, zonas = MESAS[mesa]
    m = folga / 2 - borda
    k = max(m, 0.0)
    # na quina de uma zona a distancia corre na diagonal: encolher a zona so m/raiz(2) garante `borda` tambem ali
    e = m / 2**0.5 if m > 0 else m
    fora = [box(x0 - 99 * (x0 <= 0), y0 - 99 * (y0 <= 0), x1 + 99 * (x1 >= w), y1 + 99 * (y1 >= d)).buffer(-e, join_style="mitre")
            for x0, y0, x1, y1 in zonas]
    util = box(0, 0, w, d).buffer(m, join_style="mitre").difference(unary_union(fora))
    return PlateSpec(w + 2 * k, d + 2 * k, affinity.translate(util, k, k)), k


def melhorar(base, novas, mesa="A1", folga=3.0, borda=0.5, passo=15.0, tempo=40.0, semente=0):
    """Partida a quente: `base` sao formas JA posicionadas (o arranjo do mesa.py) e `novas` as que se quer somar na
    MESMA placa. As pecas podem se sobrepor durante a busca e vao sendo afastadas ate nao restar conflito.
    Devolve [(giro em graus, dx, dy, forma final)] na ordem base + novas, com giro em torno de (0, 0) da mesa e depois
    deslocamento; None se nao achou no tempo (nao prova que e impossivel). `base` nao e alterada."""
    fim, rng = time.monotonic() + tempo, random.Random(semente)
    spec, k = _mesa_do_motor(mesa, folga, borda)
    formas = [*base, *novas]
    if sum(f.area for f in formas) > spec.usable.area:
        return None
    eng = Engine([Part(i, str(i), affinity.translate(g, k, k), frozenset({1}), 0) for i, g in enumerate(formas)], spec, folga, passo)
    s, exatas, forma_grade = _Search(eng, 1), {}, eng.shapes[TIGHT]
    for i in range(len(base)):
        s.set(i, (0, 0.0, *_crop(eng.stamp(i, 0.0, 0.0, 0.0), forma_grade)))
        exatas[i] = (0.0, 0.0, 0.0)
    for i in range(len(base), len(formas)):
        if not s.move(i):
            return None
    while time.monotonic() < fim:
        conflito = s.colliding()
        if not conflito:
            pronto, recusadas = _finish(eng, s, exatas)
            if pronto is not None and len(pronto) == 1:
                out = [None] * len(formas)
                for it in pronto[0].items:
                    # do referencial do motor (deslocado k) para o da mesa
                    c = affinity.rotate(affinity.translate(box(0, 0, 1, 1), k, k), it.angle, origin=(0, 0)).exterior.coords
                    o = affinity.rotate(box(0, 0, 1, 1), it.angle, origin=(0, 0)).exterior.coords
                    dx, dy = c[0][0] - o[0][0] + it.dx - k, c[0][1] - o[0][1] + it.dy - k
                    out[it.part] = (it.angle, dx, dy, affinity.translate(affinity.rotate(formas[it.part], it.angle, origin=(0, 0)), dx, dy))
                if e := conferir([o[3] for o in out], mesa, folga, borda):
                    raise RuntimeError("conferencia independente reprovou: " + "; ".join(e))
                return out
            for i in recusadas:  # um pouco maior daqui em diante, para a grade afastar a peca do erro de arredondamento
                exatas.pop(i, None)
                s.grown.add(i)
                q, a, _, ti, tj = s.pos[i]
                g = s.mask(i, a)[0]
                s.set(i, (q, a, g, min(max(ti - 1, 0), forma_grade[1] - g.shape[1]), min(max(tj - 1, 0), forma_grade[0] - g.shape[0])))
            continue
        rng.shuffle(conflito)
        for i in conflito:
            if time.monotonic() >= fim:
                break
            if (s.out[i] > 0 or s.o[i].any()) and s.move(i):
                exatas.pop(i, None)
        s.reweigh()
    return None


def svg(arranjo, mesa, caminho, titulo=""):
    w, d, zonas = MESAS[mesa]
    def anel(c): return "M" + "L".join(f"{x:.2f},{d - y:.2f}" for x, y in c.coords) + "Z"
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {d}" width="768" height="768"><rect width="100%" height="100%" fill="#fff" stroke="#000"/>']
    s += [f'<rect x="{a}" y="{d - y1}" width="{x1 - a}" height="{y1 - y0}" fill="#fcc"/>' for a, y0, x1, y1 in zonas]
    for i, (_, _, g) in enumerate(arranjo):
        for q in getattr(g, "geoms", [g]):
            s.append(f'<path fill-rule="evenodd" fill="hsl({i * 47 % 360} 55% 45%)" d="{"".join(anel(c) for c in [q.exterior, *q.interiors])}"/>')
    s.append(f'<text x="3" y="8" font-size="6" font-family="sans-serif">{titulo}</text></svg>')
    Path(caminho).write_text("".join(s), encoding="utf-8")
