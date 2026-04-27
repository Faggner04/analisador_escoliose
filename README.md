# Analisador Postural — Escoliose

Aplicativo de triagem postural usando visão computacional com MediaPipe e Python.

## Funcionalidades
- Detecção automática de pontos corporais via IA
- Análise de desnível de ombros, escápulas, quadril, joelhos e tornozelos
- Cálculo de desvio lateral da coluna
- Score geral de simetria corporal
- Interface web via Streamlit

## Como usar

### Instalar dependências
```bash
pip install -r requirements.txt
```

### Baixar o modelo de IA
Execute uma vez para baixar o modelo:
```bash
python -c "
import urllib.request
urllib.request.urlretrieve(
    'https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_full/float16/latest/pose_landmarker_full.task',
    'modelos/pose_landmarker.task'
)
print('Modelo baixado!')
"
```

### Rodar o app
```bash
streamlit run app.py
```

## Aviso
Este aplicativo é apenas uma ferramenta de triagem postural.
Não substitui avaliação médica ou fisioterapêutica profissional.
