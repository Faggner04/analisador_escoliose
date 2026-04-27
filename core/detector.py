import cv2
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision
import os

MODELO_PATH = os.path.join(os.path.dirname(__file__), "..", "modelos", "pose_landmarker.task")

def carregar_detector():
    base_options = mp_python.BaseOptions(model_asset_path=MODELO_PATH)
    options = vision.PoseLandmarkerOptions(base_options=base_options)
    return vision.PoseLandmarker.create_from_options(options)

def detectar_pose(detector, imagem_cv):
    if imagem_cv.shape[1] > imagem_cv.shape[0]:
        imagem_cv = cv2.rotate(imagem_cv, cv2.ROTATE_90_CLOCKWISE)
    imagem_rgb = cv2.cvtColor(imagem_cv, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=imagem_rgb)
    resultado = detector.detect(mp_image)
    return imagem_cv, resultado