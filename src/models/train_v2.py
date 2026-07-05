import os
from dotenv import load_dotenv
from ultralytics import YOLO

# 1. Carregar variáveis de ambiente
load_dotenv()

# 2. Configurar caminhos
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(BASE_DIR, 'data')

def train_model_v2():
    print("Iniciando Treinamento V2 - Foco em Generalização e Precisão...")
    
    # Carrega o modelo base YOLOv11n
    model = YOLO('yolo11n.pt')
    
    data_yaml_path = os.path.join(DATA_DIR, 'data.yaml')
    
    if not os.path.exists(data_yaml_path):
        print(f"Erro: Arquivo {data_yaml_path} não encontrado.")
        return

    # Inicia o treinamento com hiperparâmetros otimizados para generalização
    results = model.train(
        data=data_yaml_path,
        epochs=100,         # Aumentado para permitir maior convergência
        imgsz=640,          # Aumentado de 640 para 800 para capturar detalhes menores das manchas
        batch=4,           # Auto-batch: o YOLO tentará usar o máximo de memória disponível com segurança
        workers=0,          # OBRIGATÓRIO no Windows para evitar WinError 1455
        device=0,
        project=os.path.join(BASE_DIR, 'runs'),
        name='train_maracuja_v2',
        plots=True,
        patience=20,        # Mais paciência para o modelo aprender padrões complexos
      
        # --- AUMENTO DE DADOS AVANÇADO (DATA AUGMENTATION) ---
        # Essas configurações simulam variações de campo e internet
        hsv_h=0.015,        # Variação de tonalidade (ajuda com diferentes cores de frutos)
        hsv_s=0.7,          # Variação de saturação (simula cores lavadas ou vibrantes)
        hsv_v=0.4,          # Variação de brilho (essencial para fotos ao sol vs sombra)
        degrees=30.0,       # Rotação maior para fotos em ângulos diversos
        translate=0.1,      # Tradução da imagem (ajuda a detectar frutos descentralizados)
        scale=0.5,          # Escala (ajuda a detectar frutos longe ou perto)
        shear=0.0,          
        perspective=0.0001, # Pequena variação de perspectiva
        flipud=0.5,         # Flip vertical (frutos podem estar em qualquer posição)
        fliplr=0.5,         # Flip horizontal
        mosaic=1.0,         # Força o uso de Mosaic (ajuda na detecção de objetos pequenos)
        mixup=0.1,          # Combina duas imagens (ajuda o modelo a não decorar o fundo)
        copy_paste=0.1,     # Copia objetos e cola em outros fundos (aumenta exemplos da classe)
        
        # --- OTIMIZAÇÃO ---
        optimizer='auto',   # Deixa o YOLO escolher o melhor otimizador (AdamW costuma ser bom)
        cos_lr=True,        # Usa decaimento de taxa de aprendizado em cosseno (melhor convergência)
        label_smoothing=0.1 # Ajuda o modelo a ser menos "arrogante", melhorando a generalização
    )
    print("Treinamento V2 concluído!")

if __name__ == "__main__":
    train_model_v2()
