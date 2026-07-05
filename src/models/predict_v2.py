import os
from ultralytics import YOLO
import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. Configurar caminhos
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# Ajuste o nome da pasta abaixo se necessário (ex: train_maracuja_estavel)
WEIGHTS_DIR = os.path.join(BASE_DIR, 'runs', 'train_maracuja_estavel', 'weights')
SAVE_DIR = os.path.join(BASE_DIR, 'predictions')

os.makedirs(SAVE_DIR, exist_ok=True)

traducoes = {
    'fruit_brownspot': 'Mancha de Alternaria',
    'fruit_woodiness': 'Endurecimento dos Frutos',
    'fruit_healthy': 'Fruta Saudavel'
}

def predict_enhanced(image_path, conf_threshold=0.15):
    print(f"Processando imagem: {image_path} com limiar {conf_threshold}")

    # Tenta carregar o melhor modelo disponível
    model_path = os.path.join(WEIGHTS_DIR, 'best.pt')
    if not os.path.exists(model_path):
        alternativo = os.path.join(BASE_DIR, 'runs', 'train_passion_fruit-3', 'weights', 'best.pt')
        if os.path.exists(alternativo):
            model_path = alternativo
        else:
            print(f"Erro: Modelo não encontrado em {model_path}")
            return

    model = YOLO(model_path)
    
    # Carrega imagem
    original_img = cv2.imread(image_path)
    if original_img is None:
        print(f"Erro ao carregar imagem em: {image_path}")
        return

    # Inferência
    results = model.predict(source=original_img, conf=conf_threshold, imgsz=640)

    for i, r in enumerate(results):
        img_display = r.orig_img.copy()
        
        if len(r.boxes) == 0:
            print("AVISO: Nenhum maracujá detectado nesta imagem.")
        
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            
            nome_eng = model.names[cls_id]
            nome_pt = traducoes.get(nome_eng, nome_eng)
            
            label = f"{nome_pt} {conf:.2f}"
            color = (0, 255, 0) if "Saudavel" in nome_pt else (0, 0, 255)
            
            cv2.rectangle(img_display, (x1, y1), (x2, y2), color, 3)
            cv2.putText(img_display, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)

        # SALVAMENTO DA IMAGEM
        file_name = os.path.basename(image_path)
        save_path = os.path.join(SAVE_DIR, f"result_{file_name}")
        cv2.imwrite(save_path, img_display)
        print(f"Resultado salvo em: {save_path}")

        # Exibição (Opcional)
        img_rgb = cv2.cvtColor(img_display, cv2.COLOR_BGR2RGB)
        plt.figure(figsize=(10, 10))
        plt.imshow(img_rgb)
        plt.axis('off')
        plt.show()

if __name__ == "__main__":
    # COLOQUE O CAMINHO DA SUA IMAGEM AQUI
    caminho_teste = r"data\raw\valid\images\ID_LI19D9QL.jpg"  # Exemplo de caminho, ajuste conforme necessário
    
    if os.path.exists(caminho_teste):
        predict_enhanced(caminho_teste, conf_threshold=0.15)
    else:
        print(f"Arquivo não encontrado: {caminho_teste}")
