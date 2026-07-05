import os
import cv2
import numpy as np
import matplotlib.pyplot as plt
from ultralytics import YOLO

# 1. Configurar caminhos
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# Ajuste o nome da pasta abaixo se necessário (ex: train_maracuja_v3)
WEIGHTS_DIR = os.path.join(BASE_DIR, 'runs', 'train_passion_fruit-3', 'weights')
SAVE_DIR = os.path.join(BASE_DIR, 'predictions')

os.makedirs(SAVE_DIR, exist_ok=True)

traducoes = {
    'fruit_brownspot': 'Mancha de Alternaria',
    'fruit_woodiness': 'Endurecimento dos Frutos',
    'fruit_healthy': 'Fruta Saudavel'
}

def predict_enhanced_v3(image_path, conf_threshold=0.20, iou_threshold=0.45):
    print(f"Processando imagem: {image_path} com limiar de confiança {conf_threshold} e IOU {iou_threshold}")

    # Tenta carregar o melhor modelo disponível
    model_path = os.path.join(WEIGHTS_DIR, 'best.pt')
    if not os.path.exists(model_path):
        print(f"Erro: Modelo não encontrado em {model_path}. Verifique o caminho ou treine o modelo V3.")
        return

    model = YOLO(model_path)
    
    # Carrega imagem
    original_img = cv2.imread(image_path)
    if original_img is None:
        print(f"Erro ao carregar imagem em: {image_path}")
        return

    # Inferência com NMS ajustado e imgsz consistente
    results = model.predict(
        source=original_img,
        conf=conf_threshold,
        iou=iou_threshold,  # Limiar de IOU para NMS (Non-Maximum Suppression)
        imgsz=640,          # Consistente com o treinamento V3
        agnostic_nms=True   # Ajuda a evitar que classes diferentes se suprimam
    )

    for i, r in enumerate(results):
        img_display = r.orig_img.copy()
        
        if len(r.boxes) == 0:
            print("AVISO: Nenhum maracujá detectado nesta imagem. Tente diminuir o 'conf_threshold'.")
        
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            
            nome_eng = model.names[cls_id]
            nome_pt = traducoes.get(nome_eng, nome_eng) # Fallback para nome original se não traduzido
            
            label = f"{nome_pt} {conf:.2f}"
            color = (0, 255, 0) if "Saudavel" in nome_pt else (0, 0, 255)
            
            # Desenha Box
            cv2.rectangle(img_display, (x1, y1), (x2, y2), color, 3)
            
            # Ajusta a posição do texto para garantir visibilidade
            text_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.9, 2)[0]
            text_x = x1
            text_y = y1 - 10
            if text_y < text_size[1] + 10: # Se o texto estiver muito perto do topo
                text_y = y2 + text_size[1] + 10 # Coloca abaixo da caixa
            
            cv2.putText(img_display, label, (text_x, text_y), cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)

        # SALVAMENTO DA IMAGEM
        file_name = os.path.basename(image_path)
        save_path = os.path.join(SAVE_DIR, f"result_v3_{file_name}")
        cv2.imwrite(save_path, img_display)
        print(f"Resultado salvo em: {save_path}")

        # Exibição (Opcional)
        img_rgb = cv2.cvtColor(img_display, cv2.COLOR_BGR2RGB)
        plt.figure(figsize=(10, 10))
        plt.imshow(img_rgb)
        plt.axis('off')
        plt.title(f"Predição V3: {file_name}")
        plt.show()

if __name__ == "__main__":
    # COLOQUE O CAMINHO DA SUA IMAGEM AQUI
    # Exemplo: r"D:\doencas_maracuja\data\raw\valid\images\endurecimentoTeste.jpeg"
    caminho_teste = r"data\raw\valid\images\endurecTeste2.png"
    
    if os.path.exists(caminho_teste):
        predict_enhanced_v3(caminho_teste, conf_threshold=0.15, iou_threshold=0.5) # Ajuste conf_threshold e iou_threshold conforme necessário
    else:
        print(f"Arquivo não encontrado: {caminho_teste}")
