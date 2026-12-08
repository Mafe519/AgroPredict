"""
Treino 1 — Baseline
Split original do dataset: 70% treino / 20% validação / 10% teste
Data Augmentation: apenas os defaults do YOLO11 (sem técnicas extras)
Objetivo: estabelecer uma linha de base para comparação com o Treino 2.
"""
import os
from dotenv import load_dotenv
from ultralytics import YOLO

load_dotenv()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(BASE_DIR, 'data')


def train_baseline():
    print("=" * 60)
    print("TREINO 1 — BASELINE")
    print("Split: 70% treino / 20% validação / 10% teste (original)")
    print("Augmentation: padrão YOLO11 (sem extras)")
    print("=" * 60)

    model = YOLO('yolo11n.pt')

    data_yaml_path = os.path.join(DATA_DIR, 'data.yaml')
    if not os.path.exists(data_yaml_path):
        print(f"Erro: {data_yaml_path} não encontrado.")
        return

    results = model.train(
        data=data_yaml_path,
        epochs=30,
        imgsz=640,
        batch=4,
        workers=0,
        device=0,
        project=os.path.join(BASE_DIR, 'runs'),
        name='train_baseline',
        plots=True,
        patience=20,
        save=True,
        verbose=True,

        # --- AUGMENTATION: padrão YOLO11 (sem adições) ---
        # Os valores abaixo são os defaults do YOLO11 — nenhuma técnica extra.
        hsv_h=0.015,
        hsv_s=0.7,
        hsv_v=0.4,
        degrees=0.0,
        translate=0.1,
        scale=0.5,
        shear=0.0,
        perspective=0.0,
        flipud=0.0,
        fliplr=0.5,
        mosaic=1.0,
        mixup=0.0,

        # Sem regularizações extras
        label_smoothing=0.0,
        cos_lr=False,
        optimizer='SGD',
    )

    print("\nTreino 1 (Baseline) concluído!")
    print(f"Resultados salvos em: runs/train_baseline/")
    print(f"Melhor modelo: runs/train_baseline/weights/best.pt")


if __name__ == "__main__":
    train_baseline()
