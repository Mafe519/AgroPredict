import os
from dotenv import load_dotenv
from ultralytics import YOLO

# 1. Carregar variáveis de ambiente
load_dotenv()

# 2. Configurar caminhos
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(BASE_DIR, 'data')

# 3. Treinamento
def train_model():
    print("Iniciando o treinamento com otimizações de memória...")
    
    # Carrega o modelo base YOLOv11n
    model = YOLO('yolo11n.pt')
    
    # Caminho para o arquivo yaml do dataset
    data_yaml_path = os.path.join(DATA_DIR, 'data.yaml')
    
    if not os.path.exists(data_yaml_path):
        print(f"Erro: Arquivo {data_yaml_path} não encontrado.")
        return

    # Inicia o treinamento
    results = model.train(
        data=data_yaml_path,
        epochs=50,
        imgsz=640,
        batch=8,            # Reduzido para evitar CUDA Out of Memory
        device=0,           # Usa a GPU 0
        project=os.path.join(BASE_DIR, 'runs'),
        name='train_passion_fruit',
        plots=True,
        patience=10,        # Early Stopping
        amp=True,           # Economiza VRAM com precisão mista
        cache=False,        # Não guarda imagens na VRAM para poupar espaço
        workers=2,          # Menos processos paralelos de carregamento


        # --- AUMENTO DE DADOS AJUSTADO (DATA AUGMENTATION) ---
        # Reduzida a agressividade de mixup/copy_paste para melhorar precisão da bounding box
        hsv_h=0.015,        
        hsv_s=0.7,          
        hsv_v=0.4,          
        degrees=30.0,       
        translate=0.1,      
        scale=0.5,          
        shear=0.0,          
        perspective=0.0001, 
        flipud=0.5,         
        fliplr=0.5,         
        mosaic=1.0,         # Mantido, pois é eficaz para objetos pequenos
        mixup=0.0,          # Reduzido para 0 para evitar bounding boxes imprecisas
        copy_paste=0.0,     # Reduzido para 0 para evitar bounding boxes imprecisas
        
        # --- OTIMIZAÇÃO ---
        optimizer='auto',   
        cos_lr=True,        
        label_smoothing=0.1 
    )
    print("Treinamento concluído!")

if __name__ == "__main__":
    train_model()
