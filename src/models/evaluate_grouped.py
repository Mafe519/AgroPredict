"""
Avalia o Treino 1 (Baseline) e o Treino 2 (Configuração Proposta, divisão sem vazamento)
nos mesmos subconjuntos de validação e teste gerados por prepare_grouped_split.py.

Observação: as fotos de validação/teste vêm da validação original do Roboflow, que o
Treino 1 usou para escolher sua melhor época — o que favorece levemente o Treino 1.

Resultados: runs/grouped_eval/resumo_metricas.csv
"""
import csv
import os
from ultralytics import YOLO

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_YAML = os.path.join(BASE_DIR, 'data', 'data_grouped.yaml')
OUT_DIR = os.path.join(BASE_DIR, 'runs', 'grouped_eval')
MODELS = {
    'Treino 1 (Baseline)': os.path.join(BASE_DIR, 'runs', 'train_baseline', 'weights', 'best.pt'),
    'Treino 2 (Configuração Proposta)': os.path.join(BASE_DIR, 'runs', 'train_grouped', 'weights', 'best.pt'),
}

if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    rows = []
    for model_name, weights in MODELS.items():
        model = YOLO(weights)
        for split in ('val', 'test'):
            r = model.val(
                data=DATA_YAML, split=split, imgsz=640, batch=4, device=0, workers=0,
                project=OUT_DIR, name=f"{'t1' if 'Treino 1' in model_name else 't2'}_{split}",
                plots=True,
            )
            p, rc = r.box.mp, r.box.mr
            f1 = 2 * p * rc / (p + rc) if p + rc else 0.0
            rows.append([model_name, split, 'todas', f"{p:.4f}", f"{rc:.4f}", f"{f1:.4f}",
                         f"{r.box.map50:.4f}", f"{r.box.map:.4f}"])
            for i, c in enumerate(r.box.ap_class_index):
                pc, rcc = r.box.p[i], r.box.r[i]
                f1c = 2 * pc * rcc / (pc + rcc) if pc + rcc else 0.0
                rows.append([model_name, split, r.names[int(c)], f"{pc:.4f}", f"{rcc:.4f}", f"{f1c:.4f}",
                             f"{r.box.ap50[i]:.4f}", f"{r.box.ap[i]:.4f}"])

    out_csv = os.path.join(OUT_DIR, 'resumo_metricas.csv')
    with open(out_csv, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['modelo', 'subconjunto', 'classe', 'precisao', 'recall', 'f1', 'map50', 'map50_95'])
        w.writerows(rows)

    print("\n" + "\n".join(" | ".join(row) for row in rows))
    print(f"\nResumo salvo em: {out_csv}")
