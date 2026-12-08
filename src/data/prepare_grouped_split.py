"""
Divisão sem vazamento para o Treino 2 (Configuração Proposta).

O dataset do Roboflow (v1) tem 2.923 fotos originais exportadas como 7.564 arquivos:
o split de treino contém 3 cópias aumentadas de cada foto, e o split de validação
contém 585 fotos únicas, sem sobreposição com o treino.

Esta divisão mantém o treino original e separa a validação original, estratificada
por classe, em validação e teste — resultando em aproximadamente 80/10/10 por foto
original, sem nenhuma foto compartilhada entre os subconjuntos.

Uso:
    python src/data/prepare_grouped_split.py
"""
import os
import random
import shutil
from collections import Counter, defaultdict

SEED = 42
CLASSES = ['fruit_brownspot', 'fruit_healthy', 'fruit_woodiness']

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(BASE_DIR, 'data')
TRAIN_DIR = os.path.join(DATA_DIR, 'train')
SRC_VAL_DIR = os.path.join(DATA_DIR, 'valid')
OUT_VAL_DIR = os.path.join(DATA_DIR, 'valid_grp')
OUT_TEST_DIR = os.path.join(DATA_DIR, 'test_grp')
YAML_PATH = os.path.join(DATA_DIR, 'data_grouped.yaml')


def photo_id(filename):
    return filename.split('_jpg.rf.')[0]


def label_path(split_dir, image_name):
    return os.path.join(split_dir, 'labels', os.path.splitext(image_name)[0] + '.txt')


def read_classes(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8') as f:
        return [int(line.split()[0]) for line in f if line.strip()]


def main_class(classes):
    return Counter(classes).most_common(1)[0][0] if classes else -1


def stats(split_dir):
    images, instances = Counter(), Counter()
    for name in os.listdir(os.path.join(split_dir, 'images')):
        classes = read_classes(label_path(split_dir, name))
        for c in set(classes):
            images[c] += 1
        for c in classes:
            instances[c] += 1
    return images, instances


def copy_split(names, out_dir):
    for sub in ('images', 'labels'):
        os.makedirs(os.path.join(out_dir, sub), exist_ok=True)
    for name in names:
        shutil.copy2(os.path.join(SRC_VAL_DIR, 'images', name), os.path.join(out_dir, 'images', name))
        lbl = label_path(SRC_VAL_DIR, name)
        if os.path.exists(lbl):
            shutil.copy2(lbl, os.path.join(out_dir, 'labels', os.path.basename(lbl)))


def main():
    for d in (OUT_VAL_DIR, OUT_TEST_DIR):
        if os.path.exists(d):
            raise SystemExit(f"{d} já existe. Renomeie ou remova antes de gerar a divisão novamente.")

    by_class = defaultdict(list)
    for name in sorted(os.listdir(os.path.join(SRC_VAL_DIR, 'images'))):
        by_class[main_class(read_classes(label_path(SRC_VAL_DIR, name)))].append(name)

    rng = random.Random(SEED)
    val_names, test_names = [], []
    for c in sorted(by_class):
        names = by_class[c][:]
        rng.shuffle(names)
        half = len(names) // 2
        val_names += names[:half]
        test_names += names[half:]

    train_ids = {photo_id(n) for n in os.listdir(os.path.join(TRAIN_DIR, 'images'))}
    val_ids = {photo_id(n) for n in val_names}
    test_ids = {photo_id(n) for n in test_names}
    assert not (train_ids & val_ids), "vazamento treino/validação"
    assert not (train_ids & test_ids), "vazamento treino/teste"
    assert not (val_ids & test_ids), "vazamento validação/teste"

    copy_split(val_names, OUT_VAL_DIR)
    copy_split(test_names, OUT_TEST_DIR)

    with open(YAML_PATH, 'w', encoding='utf-8') as f:
        f.write(f"path: {DATA_DIR}\n")
        f.write("train: train/images\n")
        f.write("val: valid_grp/images\n")
        f.write("test: test_grp/images\n\n")
        f.write(f"nc: {len(CLASSES)}\n")
        f.write(f"names: {CLASSES}\n")

    total_ids = len(train_ids) + len(val_ids) + len(test_ids)
    print("Verificação de vazamento: OK (nenhuma foto original compartilhada)\n")
    print(f"{'Subconjunto':<12}{'Arquivos':>10}{'Fotos':>8}{'% fotos':>9}")
    for label, d, ids in (('Treino', TRAIN_DIR, train_ids),
                          ('Validação', OUT_VAL_DIR, val_ids),
                          ('Teste', OUT_TEST_DIR, test_ids)):
        n_files = len(os.listdir(os.path.join(d, 'images')))
        print(f"{label:<12}{n_files:>10}{len(ids):>8}{len(ids) / total_ids:>9.1%}")

    print("\nImagens / instâncias por classe:")
    for label, d in (('Treino', TRAIN_DIR), ('Validação', OUT_VAL_DIR), ('Teste', OUT_TEST_DIR)):
        imgs, inst = stats(d)
        row = ", ".join(f"{CLASSES[c]}={imgs[c]}/{inst[c]}" for c in range(len(CLASSES)))
        print(f"  {label:<10} {row}  (total inst. {sum(inst.values())})")
    print(f"\nArquivo de configuração: {YAML_PATH}")


if __name__ == "__main__":
    main()
