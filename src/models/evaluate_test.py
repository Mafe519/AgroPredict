"""
Avaliação do modelo selecionado (Treino 2 - Configuração Proposta)
no conjunto de TESTE independente (755 imagens, 10% do total).

Resultado salvo em: runs/val_test/
"""

from ultralytics import YOLO

MODEL_PATH = "runs/train_optimized/weights/best.pt"
DATA_YAML  = "data/data_optimized.yaml"

if __name__ == "__main__":
    model = YOLO(MODEL_PATH)

    results = model.val(
        data=DATA_YAML,
        split="test",
        imgsz=640,
        batch=4,
        device=0,           # GPU; troque por "cpu" se necessário
        project="runs",
        name="val_test",
        save_json=True,
    )

    print("\n===== Métricas no conjunto de TESTE =====")
    print(f"Precisão:     {results.box.mp:.4f}")
    print(f"Recall:       {results.box.mr:.4f}")
    print(f"mAP@0.5:      {results.box.map50:.4f}")
    print(f"mAP@0.5:0.95: {results.box.map:.4f}")
    print("\nMétricas por classe:")
    for i, name in enumerate(results.names.values()):
        print(f"  {name}: AP@0.5 = {results.box.ap50[i]:.4f}")
    print("\nResultados completos salvos em: runs/val_test/")
