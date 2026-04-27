import streamlit as st
import cv2
import numpy as np
import tempfile, os
from core.detector import carregar_detector, detectar_pose
from core.calculos import extrair_pontos, calcular_metricas, classificar
from core.visualizacao import desenhar_analise

st.set_page_config(page_title="Analisador de Escoliose", layout="wide")
st.title("Analisador Postural — Escoliose")
st.caption("Faça upload de uma foto de costas, em pé, corpo inteiro visível.")

@st.cache_resource
def get_detector():
    return carregar_detector()

detector = get_detector()
foto = st.file_uploader("Selecione a foto", type=["jpg", "jpeg", "png"])

if foto:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
        tmp.write(foto.read())
        tmp_path = tmp.name

    imagem_cv = cv2.imread(tmp_path)
    os.unlink(tmp_path)

    if imagem_cv is None:
        st.error("Não foi possível carregar a imagem.")
        st.stop()

    imagem_cv, resultado = detectar_pose(detector, imagem_cv)

    if not resultado.pose_landmarks:
        st.error("Nenhuma pose detectada. Tente com outra foto.")
        st.stop()

    h, w, _ = imagem_cv.shape
    pontos   = extrair_pontos(resultado.pose_landmarks[0], w, h)
    metricas = calcular_metricas(pontos)
    img_anotada = desenhar_analise(imagem_cv, pontos, metricas)
    img_rgb = cv2.cvtColor(img_anotada, cv2.COLOR_BGR2RGB)

    col_foto, col_dados = st.columns([1, 1])

    with col_foto:
        st.subheader("Imagem analisada")
        st.image(img_rgb, use_container_width=True)

    with col_dados:
        st.subheader("Resultados")
        st.metric("Score de Simetria", f"{metricas['score']}/100")
        st.divider()

        dados = [
            ("Ombros",     metricas["ao"]),
            ("Escápulas",  metricas["ae"]),
            ("Quadril",    metricas["aq"]),
            ("Joelhos",    metricas["aj"]),
            ("Tornozelos", metricas["at"]),
        ]

        for nome, angulo in dados:
            risco, _, status = classificar(angulo)
            with st.expander(f"{nome} — {risco}  ({angulo:.1f}°)"):
                if status == "normal":
                    st.success(f"✓ {risco} — sem assimetria significativa")
                elif status == "info":
                    st.info(f"↗ {risco} — assimetria leve")
                elif status == "warning":
                    st.warning(f"⚠ {risco} — acompanhamento recomendado")
                else:
                    st.error(f"✖ {risco} — avaliação profissional necessária")

        st.divider()
        st.write(f"**Desvio lateral da coluna:** {abs(metricas['desvio_coluna']):.0f}px para a {metricas['dir_desvio']}")
        st.write(f"**Inclinação do tronco:** {metricas['inclinacao']:.1f}°")
        st.divider()
        st.warning("⚠️ Resultado de triagem apenas. Não substitui avaliação médica profissional.")