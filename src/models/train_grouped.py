"""
Treino 2 — Configuração Proposta (divisão sem vazamento)

Mesma configuração de augmentation e otimização do Treino 2 original, usando a divisão
gerada por prepare_grouped_split.py: treino original do Roboflow (2.338 fotos) e a
validação original separada em validação (291 fotos) e teste (294 fotos).

ANTES DE RODAR:
    python src/data/prepare_grouped_split.py
"""
import os
from ultralytics import YOLO

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_YAML = os.path.join(BASE_DIR, 'data', 'data_grouped.yaml')


def train_grouped():
    if not os.path.exists(DATA_YAML):
        raise SystemExit("data_grouped.yaml não encontrado. Rode antes: python src/data/prepare_grouped_split.py")

    model = YOLO('yolo11n.pt')
    model.train(
        data=DATA_YAML,
        epochs=30,
        imgsz=640,
        batch=4,
        workers=0,
        device=0,
        project=os.path.join(BASE_DIR, 'runs'),
        name='train_grouped',
        plots=True,
        patience=20,
        save=True,
        verbose=True,
        seed=0,
        deterministic=True,

        hsv_h=0.015,
        hsv_s=0.7,
        hsv_v=0.4,
        degrees=30.0,
        translate=0.1,
        scale=0.5,
        shear=0.0,
        perspective=0.0001,
        flipud=0.5,
        fliplr=0.5,
        mosaic=1.0,
        mixup=0.1,

        optimizer='auto',
        cos_lr=True,
    )

    print("\nTreino concluído. Melhor modelo: runs/train_grouped/weights/best.pt")
    print("Próximo passo: python src/models/evaluate_grouped.py")


if __name__ == "__main__":
    train_grouped()
