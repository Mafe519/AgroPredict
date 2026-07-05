import os
import shutil

# Define o diretório base do projeto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(BASE_DIR, 'data')
RAW_DATA_DIR = os.path.join(DATA_DIR, 'raw')

def organize_dataset():
    print("Organizando o dataset...")

    # Cria o diretório 'raw' se não existir
    os.makedirs(RAW_DATA_DIR, exist_ok=True)

    # Move os conteúdos da pasta 'data' para 'data/raw'
    # Exclui 'raw' e 'processed' para evitar mover a si mesmos
    items_to_move = [item for item in os.listdir(DATA_DIR) if item not in ['raw', 'processed']]

    if not items_to_move:
        print("Nenhum item encontrado para mover na pasta 'data'. Dataset já pode estar organizado.")
        return

    for item in items_to_move:
        src_path = os.path.join(DATA_DIR, item)
        dst_path = os.path.join(RAW_DATA_DIR, item)
        print(f"Movendo {src_path} para {dst_path}")
        try:
            if os.path.isdir(src_path):
                shutil.move(src_path, dst_path)
            else:
                shutil.move(src_path, dst_path)
        except Exception as e:
            print(f"Erro ao mover {item}: {e}")

    print("Organização do dataset concluída.")

    # Opcional: Atualizar o data.yaml se ele foi movido e precisa de caminhos relativos
    # Esta parte dependerá do conteúdo exato do data.yaml. Por enquanto, assumimos que
    # o YOLO conseguirá encontrar os caminhos relativos a partir do data.yaml em data/raw.

if __name__ == "__main__":
    organize_dataset()
