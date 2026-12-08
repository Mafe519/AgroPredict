"""
Treino 1 (Baseline) repetido na divisão por fotografia.

Usa a mesma configuração do Treino 1 original, mas valida apenas nas 291 fotografias de
valid_grp, mantendo as 294 fotografias de test_grp fora do treinamento e da escolha dos pesos.

Antes de rodar, data/data_grouped.yaml deve existir (src/data/prepare_grouped_split.py).
Próximo passo: python src/models/evaluate_independent.py
"""
import os

from ultralytics import YOLO

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_YAML = os.path.join(BASE_DIR, 'data', 'data_grouped.yaml')
BASE_MODEL = os.path.join(BASE_DIR, 'yolo11n.pt')
RUN_NAME = 'train_baseline_grouped'

TRAIN_ARGS = dict(
    data=DATA_YAML,
    epochs=30,
    imgsz=640,
    batch=4,
    workers=0,
    device=0,
    project=os.path.join(BASE_DIR, 'runs'),
    name=RUN_NAME,
    plots=True,
    patience=20,
    save=True,
    verbose=True,
    seed=0,
    deterministic=True,

    # Aumento de dados padrão, sem técnicas adicionais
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

    cos_lr=False,
    optimizer='SGD',
)


def main():
    for caminho, ajuda in ((DATA_YAML, "rode src/data/prepare_grouped_split.py"), (BASE_MODEL, "yolo11n.pt não encontrado")):
        if not os.path.exists(caminho):
            raise SystemExit(f"{caminho} não encontrado: {ajuda}.")

    destino = os.path.join(BASE_DIR, 'runs', RUN_NAME)
    if os.path.exists(destino):
        raise SystemExit(f"{destino} já existe. Renomeie a pasta antes de treinar novamente.")

    YOLO(BASE_MODEL).train(**TRAIN_ARGS)
    print(f"\nTreino concluído. Pesos em: {os.path.join(destino, 'weights', 'best.pt')}")
    print("Próximo passo: python src/models/evaluate_independent.py")


if __name__ == "__main__":
    main()
