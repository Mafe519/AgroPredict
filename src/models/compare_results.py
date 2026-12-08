"""
Gera o relatório comparativo entre Treino 1 (Baseline) e Treino 2 (Otimizado).
Produz:
  - Tabela de métricas finais (Precision, Recall, F1, mAP@50, mAP@50-95)
  - Curvas de aprendizado sobrepostas (loss e mAP por época)
  - Localização das matrizes de confusão geradas pelo YOLO

Execute após ambos os treinos concluírem:
  python src/models/compare_results.py
"""
import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RUNS_DIR = os.path.join(BASE_DIR, 'runs')
OUTPUT_DIR = os.path.join(BASE_DIR, 'runs', 'comparison')

EXPERIMENTS = {
    'Treino 1 (Baseline)': 'train_baseline',
    'Treino 2 (Otimizado)': 'train_optimized',
}

COLORS = {
    'Treino 1 (Baseline)': '#2563EB',   # azul
    'Treino 2 (Otimizado)': '#16A34A',  # verde
}


def load_results(run_name):
    path = os.path.join(RUNS_DIR, run_name, 'results.csv')
    if not os.path.exists(path):
        print(f"  [aviso] Arquivo não encontrado: {path}")
        return None
    df = pd.read_csv(path)
    df.columns = df.columns.str.strip()
    return df


def get_best_epoch_metrics(df):
    """Retorna as métricas da época com melhor mAP@50."""
    if df is None:
        return None
    map_col = 'metrics/mAP50(B)'
    if map_col not in df.columns:
        map_col = [c for c in df.columns if 'mAP50' in c and '95' not in c]
        if not map_col:
            return None
        map_col = map_col[0]
    best_idx = df[map_col].idxmax()
    return df.loc[best_idx]


def print_comparison_table(data):
    print("\n" + "=" * 70)
    print("RELATÓRIO COMPARATIVO — MÉTRICAS FINAIS (melhor época)")
    print("=" * 70)

    metric_map = {
        'metrics/precision(B)': 'Precision',
        'metrics/recall(B)':    'Recall',
        'metrics/mAP50(B)':     'mAP@0.5',
        'metrics/mAP50-95(B)':  'mAP@0.5:0.95',
        'val/box_loss':         'Val Box Loss',
        'val/cls_loss':         'Val Cls Loss',
    }

    header = f"{'Métrica':<22}" + "".join(f"{name:<24}" for name in data.keys())
    print(header)
    print("-" * 70)

    for col, label in metric_map.items():
        row = f"{label:<22}"
        for name, metrics in data.items():
            if metrics is not None and col in metrics.index:
                row += f"{metrics[col]:.4f}{'':18}"
            else:
                row += f"{'N/A':<24}"
        print(row)

    print("=" * 70)

    # F1-Score estimado (não gerado diretamente pelo YOLO no results.csv)
    print("\nNota: F1-Score = 2 * (Precision * Recall) / (Precision + Recall)")
    for name, metrics in data.items():
        if metrics is not None:
            p = metrics.get('metrics/precision(B)', None)
            r = metrics.get('metrics/recall(B)', None)
            if p and r and (p + r) > 0:
                f1 = 2 * p * r / (p + r)
                print(f"  {name}: F1 = {f1:.4f}")


def plot_learning_curves(dfs):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    metrics_to_plot = [
        ('train/box_loss',      'Train Box Loss'),
        ('val/box_loss',        'Val Box Loss'),
        ('metrics/mAP50(B)',    'mAP@0.5'),
        ('metrics/mAP50-95(B)', 'mAP@0.5:0.95'),
        ('metrics/precision(B)','Precision'),
        ('metrics/recall(B)',   'Recall'),
    ]

    fig = plt.figure(figsize=(16, 10))
    fig.suptitle('Curvas de Aprendizado: Treino 1 (Baseline) vs Treino 2 (Otimizado)',
                 fontsize=14, fontweight='bold', y=0.98)

    gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.4, wspace=0.35)

    for idx, (col, title) in enumerate(metrics_to_plot):
        ax = fig.add_subplot(gs[idx // 3, idx % 3])
        ax.set_title(title, fontsize=11)
        ax.set_xlabel('Época', fontsize=9)
        ax.grid(True, alpha=0.3)

        for name, df in dfs.items():
            if df is None or col not in df.columns:
                continue
            epochs = df['epoch'] if 'epoch' in df.columns else range(len(df))
            ax.plot(epochs, df[col], label=name, color=COLORS[name], linewidth=1.8)

        ax.legend(fontsize=8, loc='best')

    out_path = os.path.join(OUTPUT_DIR, 'learning_curves_comparison.png')
    plt.savefig(out_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"\nCurvas de aprendizado salvas: {out_path}")


def check_confusion_matrices():
    print("\n--- MATRIZES DE CONFUSÃO ---")
    for name, run in EXPERIMENTS.items():
        cm_path = os.path.join(RUNS_DIR, run, 'confusion_matrix_normalized.png')
        cm_path2 = os.path.join(RUNS_DIR, run, 'confusion_matrix.png')
        if os.path.exists(cm_path):
            print(f"  {name}: {cm_path}")
        elif os.path.exists(cm_path2):
            print(f"  {name}: {cm_path2}")
        else:
            print(f"  {name}: não encontrada (execute o treino primeiro)")


def print_volumetry_reminder():
    print("\n--- VOLUMETRIA ---")
    print("Para obter a volumetria completa (antes/depois do augmentation),")
    print("execute: python src/data/prepare_optimized_split.py")
    print("O script imprime a contagem por classe e por split ao ser executado.")


if __name__ == "__main__":
    print("Carregando resultados dos treinos...\n")

    dfs = {}
    best_metrics = {}
    for name, run in EXPERIMENTS.items():
        df = load_results(run)
        dfs[name] = df
        best_metrics[name] = get_best_epoch_metrics(df)
        status = "OK" if df is not None else "NÃO ENCONTRADO"
        print(f"  {name} ({run}): {status}")

    print_comparison_table(best_metrics)
    plot_learning_curves(dfs)
    check_confusion_matrices()
    print_volumetry_reminder()

    print("\nRelatório gerado em:", OUTPUT_DIR)
