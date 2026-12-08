"""
Prepara o dataset para o Treino 2 (Otimizado).
Reagrupa todas as imagens (train + valid + test) e re-divide em 80/10/10
mantendo a proporção de classes (stratified split).
Gera: data/train_opt, data/valid_opt, data/test_opt e data/data_optimized.yaml
"""
import os
import shutil
import random
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(BASE_DIR, 'data')

ORIGINAL_SPLITS = ['train', 'valid', 'test']
NEW_SPLITS = {
    'train_opt': 0.80,
    'valid_opt': 0.10,
    'test_opt':  0.10,
}

SEED = 42


def collect_samples():
    """Coleta todos os pares (imagem, label) agrupados por classe."""
    samples_by_class = defaultdict(list)
    total = 0

    for split in ORIGINAL_SPLITS:
        img_dir = os.path.join(DATA_DIR, split, 'images')
        lbl_dir = os.path.join(DATA_DIR, split, 'labels')

        if not os.path.isdir(img_dir):
            print(f"  [aviso] Pasta não encontrada: {img_dir}")
            continue

        for fname in os.listdir(img_dir):
            if not fname.lower().endswith(('.jpg', '.jpeg', '.png')):
                continue
            stem = os.path.splitext(fname)[0]
            lbl_path = os.path.join(lbl_dir, stem + '.txt')

            # Determina a classe dominante a partir do label YOLO
            dominant_class = _get_dominant_class(lbl_path)
            samples_by_class[dominant_class].append({
                'img': os.path.join(img_dir, fname),
                'lbl': lbl_path if os.path.exists(lbl_path) else None,
            })
            total += 1

    return samples_by_class, total


def _get_dominant_class(lbl_path):
    """Retorna o ID da classe com mais anotações no arquivo de label."""
    if not os.path.exists(lbl_path):
        return -1
    counts = defaultdict(int)
    try:
        with open(lbl_path) as f:
            for line in f:
                parts = line.strip().split()
                if parts:
                    counts[int(parts[0])] += 1
    except Exception:
        return -1
    return max(counts, key=counts.get) if counts else -1


def stratified_split(samples_by_class):
    """Divide cada classe proporcionalmente entre os novos splits."""
    split_samples = {k: [] for k in NEW_SPLITS}
    rng = random.Random(SEED)

    for cls, samples in samples_by_class.items():
        rng.shuffle(samples)
        n = len(samples)
        ratios = list(NEW_SPLITS.values())
        sizes = [int(r * n) for r in ratios]
        # Distribui o restante ao split maior (train_opt)
        sizes[0] += n - sum(sizes)

        keys = list(NEW_SPLITS.keys())
        idx = 0
        for key, size in zip(keys, sizes):
            split_samples[key].extend(samples[idx: idx + size])
            idx += size

    return split_samples


def copy_files(split_samples):
    """Copia imagens e labels para as novas pastas."""
    for split_name, samples in split_samples.items():
        img_out = os.path.join(DATA_DIR, split_name, 'images')
        lbl_out = os.path.join(DATA_DIR, split_name, 'labels')
        os.makedirs(img_out, exist_ok=True)
        os.makedirs(lbl_out, exist_ok=True)

        for s in samples:
            shutil.copy2(s['img'], os.path.join(img_out, os.path.basename(s['img'])))
            if s['lbl']:
                shutil.copy2(s['lbl'], os.path.join(lbl_out, os.path.basename(s['lbl'])))

        print(f"  {split_name}: {len(samples)} amostras")


def write_yaml():
    yaml_path = os.path.join(DATA_DIR, 'data_optimized.yaml')
    content = (
        "train: ../train_opt/images\n"
        "val:   ../valid_opt/images\n"
        "test:  ../test_opt/images\n"
        "\n"
        "nc: 3\n"
        "names: ['fruit_brownspot', 'fruit_healthy', 'fruit_woodiness']\n"
    )
    with open(yaml_path, 'w') as f:
        f.write(content)
    print(f"\nArquivo YAML criado: {yaml_path}")


def print_volumetry(samples_by_class, split_samples, total_original):
    class_names = {0: 'fruit_brownspot', 1: 'fruit_healthy', 2: 'fruit_woodiness', -1: 'sem_label'}
    print("\n--- VOLUMETRIA DO DATASET ---")
    print(f"Total de imagens originais: {total_original}")
    print("\nDistribuição por classe (original):")
    for cls, samples in sorted(samples_by_class.items()):
        print(f"  {class_names.get(cls, cls)}: {len(samples)}")
    print("\nDistribuição por split (novo 80/10/10):")
    for split_name, samples in split_samples.items():
        print(f"  {split_name}: {len(samples)}")


if __name__ == "__main__":
    print("Preparando split otimizado (80/10/10)...\n")

    # Limpa splits antigos se existirem
    for split_name in NEW_SPLITS:
        dest = os.path.join(DATA_DIR, split_name)
        if os.path.exists(dest):
            shutil.rmtree(dest)
            print(f"  Removido: {dest}")

    samples_by_class, total = collect_samples()

    if total == 0:
        print("Nenhuma imagem encontrada. Verifique se o dataset está em data/train, data/valid e data/test.")
    else:
        split_samples = stratified_split(samples_by_class)
        print_volumetry(samples_by_class, split_samples, total)
        print("\nCopiando arquivos...")
        copy_files(split_samples)
        write_yaml()
        print("\nConcluído! Execute train_optimized.py para iniciar o Treino 2.")
