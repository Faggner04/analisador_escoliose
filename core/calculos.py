import numpy as np

def angulo_desnivel(a, b):
    return np.degrees(np.arctan2(abs(a[1]-b[1]), abs(a[0]-b[0])))

def desnivel_px(a, b):
    return abs(a[1] - b[1])

def classificar(angulo):
    if angulo < 3:    return "Normal",   (0, 200, 0),   "normal"
    elif angulo < 7:  return "Leve",     (0, 200, 255), "info"
    elif angulo < 15: return "Moderado", (0, 140, 255), "warning"
    else:             return "Severo",   (0, 0, 255),   "error"

def simetria_score(angulos):
    return round(max(0, 100 - np.mean(angulos) * 6), 1)

def extrair_pontos(landmarks, w, h):
    def px(p): return np.array([p.x * w, p.y * h])

    ombro_esq     = px(landmarks[11])
    ombro_dir     = px(landmarks[12])
    quadril_esq   = px(landmarks[23])
    quadril_dir   = px(landmarks[24])
    joelho_esq    = px(landmarks[25])
    joelho_dir    = px(landmarks[26])
    tornozelo_esq = px(landmarks[27])
    tornozelo_dir = px(landmarks[28])

    centro_ombros  = (ombro_esq + ombro_dir) / 2
    centro_quadril = (quadril_esq + quadril_dir) / 2

    escapula_esq = np.array([
        (ombro_esq[0] + centro_ombros[0]) / 2,
        ombro_esq[1] + (centro_quadril[1] - centro_ombros[1]) * 0.25
    ])
    escapula_dir = np.array([
        (ombro_dir[0] + centro_ombros[0]) / 2,
        ombro_dir[1] + (centro_quadril[1] - centro_ombros[1]) * 0.25
    ])

    c7 = np.array([centro_ombros[0], centro_ombros[1] - (centro_quadril[1] - centro_ombros[1]) * 0.15])
    l5 = np.array([centro_quadril[0], centro_quadril[1]])

    return {
        "ombro_esq": ombro_esq, "ombro_dir": ombro_dir,
        "escapula_esq": escapula_esq, "escapula_dir": escapula_dir,
        "quadril_esq": quadril_esq, "quadril_dir": quadril_dir,
        "joelho_esq": joelho_esq, "joelho_dir": joelho_dir,
        "tornozelo_esq": tornozelo_esq, "tornozelo_dir": tornozelo_dir,
        "centro_ombros": centro_ombros, "centro_quadril": centro_quadril,
        "c7": c7, "l5": l5
    }

def calcular_metricas(pontos):
    p = pontos
    ao = angulo_desnivel(p["ombro_esq"],     p["ombro_dir"])
    ae = angulo_desnivel(p["escapula_esq"],  p["escapula_dir"])
    aq = angulo_desnivel(p["quadril_esq"],   p["quadril_dir"])
    aj = angulo_desnivel(p["joelho_esq"],    p["joelho_dir"])
    at = angulo_desnivel(p["tornozelo_esq"], p["tornozelo_dir"])

    desvio_coluna = p["c7"][0] - p["l5"][0]
    vetor_tronco  = p["centro_ombros"] - p["centro_quadril"]
    inclinacao    = np.degrees(np.arctan2(vetor_tronco[0], -vetor_tronco[1]))
    score         = simetria_score([ao, ae, aq, aj, at])

    return {
        "ao": ao, "ae": ae, "aq": aq, "aj": aj, "at": at,
        "desvio_coluna": desvio_coluna,
        "dir_desvio": "direita" if desvio_coluna > 0 else "esquerda",
        "inclinacao": inclinacao,
        "score": score
    }