"""
Avaliação final com seleção pela validação e teste reservado.

1. Avalia os dois modelos nas 291 fotografias de validação.
2. Seleciona o modelo com maior mAP@0.5:0.95 e registra a decisão em selecao.json.
3. Somente depois avalia os dois modelos nas 294 fotografias de teste.

Resultados: runs/independent_eval/
"""
import csv
import json
import os

from ultralytics import YOLO

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_YAML = os.path.join(BASE_DIR, 'data', 'data_grouped.yaml')
OUT_DIR = os.path.join(BASE_DIR, 'runs', 'independent_eval')
MODELS = {
    'Treino 1 (Baseline)': ('t1', os.path.join(BASE_DIR, 'runs', 'train_baseline_grouped', 'weights', 'best.pt')),
    'Treino 2 (Configuração Proposta)': ('t2', os.path.join(BASE_DIR, 'runs', 'train_grouped', 'weights', 'best.pt')),
}


def avaliar(rotulo, sigla, pesos, split, out_dir):
    r = YOLO(pesos).val(
        data=DATA_YAML, split=split, imgsz=640, batch=4, device=0, workers=0,
        project=out_dir, name=f"{sigla}_{split}", exist_ok=True, plots=True,
    )
    p, rc = r.box.mp, r.box.mr
    f1 = 2 * p * rc / (p + rc) if p + rc else 0.0
    linhas = [[rotulo, split, 'todas', f"{p:.4f}", f"{rc:.4f}", f"{f1:.4f}", f"{r.box.map50:.4f}", f"{r.box.map:.4f}"]]
    for i, c in enumerate(r.box.ap_class_index):
        pc, rcc = r.box.p[i], r.box.r[i]
        f1c = 2 * pc * rcc / (pc + rcc) if pc + rcc else 0.0
        linhas.append([rotulo, split, r.names[int(c)], f"{pc:.4f}", f"{rcc:.4f}", f"{f1c:.4f}",
                       f"{r.box.ap50[i]:.4f}", f"{r.box.ap[i]:.4f}"])
    return float(r.box.map), linhas


def main(models=None, out_dir=OUT_DIR):
    models = models or MODELS
    for rotulo, (_, pesos) in models.items():
        if not os.path.exists(pesos):
            raise SystemExit(f"Pesos de {rotulo} não encontrados: {pesos}")
    os.makedirs(out_dir, exist_ok=True)

    linhas, fitness = [], {}
    for rotulo, (sigla, pesos) in models.items():
        fitness[rotulo], parcial = avaliar(rotulo, sigla, pesos, 'val', out_dir)
        linhas += parcial

    selecionado = max(fitness, key=fitness.get)
    with open(os.path.join(out_dir, 'selecao.json'), 'w', encoding='utf-8') as f:
        json.dump({
            'criterio': 'maior mAP@0.5:0.95 na validação (291 fotografias)',
            'map50_95_validacao': {k: round(v, 4) for k, v in fitness.items()},
            'modelo_selecionado': selecionado,
            'pesos': models[selecionado][1],
        }, f, ensure_ascii=False, indent=2)
    print(f"\nModelo selecionado pela validação: {selecionado}\n")

    for rotulo, (sigla, pesos) in models.items():
        linhas += avaliar(rotulo, sigla, pesos, 'test', out_dir)[1]

    caminho = os.path.join(out_dir, 'resumo_metricas.csv')
    with open(caminho, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['modelo', 'subconjunto', 'classe', 'precisao', 'recall', 'f1', 'map50', 'map50_95'])
        w.writerows(linhas)

    print("\n" + "\n".join(" | ".join(l) for l in linhas))
    print(f"\nResumo salvo em: {caminho}")


if __name__ == "__main__":
    main()
