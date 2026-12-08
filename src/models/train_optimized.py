"""
Treino 2 — Otimizado
Split recomendado: 80% treino / 10% validação / 10% teste (stratified)
Data Augmentation: técnicas avançadas para mitigar overfitting e melhorar generalização.

ANTES DE RODAR: execute prepare_optimized_split.py para gerar o split 80/10/10.
  python src/data/prepare_optimized_split.py
"""
import os
from dotenv import load_dotenv
from ultralytics import YOLO

load_dotenv()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(BASE_DIR, 'data')


def train_optimized():
    print("=" * 60)
    print("TREINO 2 — OTIMIZADO")
    print("Split: 80% treino / 10% validação / 10% teste (stratified)")
    print("Augmentation: avançado (rotação, flip, mosaic, mixup)")
    print("=" * 60)

    model = YOLO('yolo11n.pt')

    data_yaml_path = os.path.join(DATA_DIR, 'data_optimized.yaml')
    if not os.path.exists(data_yaml_path):
        print(f"Erro: {data_yaml_path} não encontrado.")
        print("Execute primeiro: python src/data/prepare_optimized_split.py")
        return

    results = model.train(
        data=data_yaml_path,
        epochs=30,
        imgsz=640,
        batch=4,
        workers=0,
        device=0,
        project=os.path.join(BASE_DIR, 'runs'),
        name='train_optimized',
        plots=True,
        patience=20,
        save=True,
        verbose=True,

        # --- AUGMENTATION AVANÇADO ---
        # Variações de cor: simula diferentes condições de iluminação e câmeras
        hsv_h=0.015,       # Variação de tonalidade
        hsv_s=0.7,         # Variação de saturação
        hsv_v=0.4,         # Variação de brilho

        # Transformações geométricas: simula diferentes ângulos e posições
        degrees=30.0,      # Rotação até 30° (fotos em campo têm ângulos variados)
        translate=0.1,     # Translação horizontal/vertical
        scale=0.5,         # Zoom in/out
        shear=0.0,
        perspective=0.0001,

        # Flips: frutos aparecem em qualquer orientação
        flipud=0.5,        # Flip vertical (50% de probabilidade)
        fliplr=0.5,        # Flip horizontal (50% de probabilidade)

        # Composição de imagens: força o modelo a aprender contexto
        mosaic=1.0,        # Combina 4 imagens em 1 (melhora detecção de objetos pequenos)
        mixup=0.1,         # Mistura duas imagens (reduz overfitting ao fundo)

        # Regularização e otimização
        optimizer='auto',
        cos_lr=True,       # Cosine LR annealing (convergência mais suave)
        label_smoothing=0.1,  # Evita que o modelo fique "arrogante" nas previsões
    )

    print("\nTreino 2 (Otimizado) concluído!")
    print(f"Resultados salvos em: runs/train_optimized/")
    print(f"Melhor modelo: runs/train_optimized/weights/best.pt")


if __name__ == "__main__":
    train_optimized()
