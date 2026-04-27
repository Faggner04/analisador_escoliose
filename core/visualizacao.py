import cv2
import numpy as np
from core.calculos import angulo_desnivel, classificar

def desenhar_analise(imagem_cv, pontos, metricas):
    img = imagem_cv.copy()
    h, w, _ = img.shape

    p = pontos
    m = metricas

    _, co, _ = classificar(m["ao"])
    _, ce, _ = classificar(m["ae"])
    _, cq, _ = classificar(m["aq"])
    _, cj, _ = classificar(m["aj"])
    _, ct, _ = classificar(m["at"])

    def draw_point(pt, cor, label):
        cx, cy = int(pt[0]), int(pt[1])
        cv2.circle(img, (cx, cy), 7, cor, -1)
        cv2.circle(img, (cx, cy), 7, (255,255,255), 1)
        cv2.putText(img, label, (cx+10, cy+4), cv2.FONT_HERSHEY_SIMPLEX, 0.45, cor, 2)

    def draw_angulo(pe, pd, cor, angulo):
        centro = ((pe + pd) / 2).astype(int)
        cv2.putText(img, f"{angulo:.1f}g", (centro[0]-20, centro[1]-8),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.4, cor, 1)

    # Linha vertical de referencia
    cv2.line(img, (w//2, 0), (w//2, h), (80, 80, 80), 1)

    # Coluna estimada
    coluna = [p["c7"], p["centro_ombros"], p["centro_quadril"], p["l5"]]
    for i in range(len(coluna)-1):
        cv2.line(img, tuple(coluna[i].astype(int)), tuple(coluna[i+1].astype(int)), (200,200,200), 1)

    # Pares
    pares = [
        (p["ombro_esq"],     p["ombro_dir"],     co, "a",    "a'",   m["ao"]),
        (p["escapula_esq"],  p["escapula_dir"],  ce, "b",    "b'",   m["ae"]),
        (p["quadril_esq"],   p["quadril_dir"],   cq, "c",    "c'",   m["aq"]),
        (p["joelho_esq"],    p["joelho_dir"],    cj, "Jo E", "Jo D", m["aj"]),
        (p["tornozelo_esq"], p["tornozelo_dir"], ct, "To E", "To D", m["at"]),
    ]

    for pe, pd, cor, le, ld, ang in pares:
        cv2.line(img, tuple(pe.astype(int)), tuple(pd.astype(int)), cor, 1)
        draw_point(pe, cor, le)
        draw_point(pd, cor, ld)
        draw_angulo(pe, pd, cor, ang)

    draw_point(p["c7"], (255,255,100), "C7")
    draw_point(p["l5"], (255,255,100), "L5")

    return img