import os
from ultralytics import YOLO
import cv2
import matplotlib.pyplot as plt

# 1. Configurar caminhos
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WEIGHTS_DIR = os.path.join(BASE_DIR, 'runs', 'train_maracuja_v2-2', 'weights')

# 2. Mapeamento de tradução (ajuste conforme as classes do seu data.yaml)
traducoes = {
    'fruit_brownspot': 'Mancha de Alternaria',
    'fruit_woodiness': 'Endurecimento dos Frutos',
    'fruit_healthy': 'Fruta Saudavel'
}

def predict_image(image_path):
    print(f"Realizando predição para: {image_path}")

    # Carrega o modelo treinado
    model_path = os.path.join(WEIGHTS_DIR, 'best.pt')
    if not os.path.exists(model_path):
        print(f"Erro: Modelo treinado não encontrado em {model_path}. Certifique-se de ter treinado o modelo primeiro.")
        return
    model = YOLO(model_path)

    # Realiza a predição
    results = model.predict(source=image_path, conf=0.4, save=True, project=os.path.join(BASE_DIR, 'predictions'))

    # Processa e exibe os resultados
    for r in results:
        img = r.orig_img.copy()
        for box in r.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cls_id = int(box.cls[0])
            conf = box.conf[0]

            # Obtém nome original e traduz
            nome_eng = model.names[cls_id]
            nome_pt = traducoes.get(nome_eng, nome_eng)
            label = f"{nome_pt} {conf:.2f}"

            # Desenha na imagem com OpenCV
            cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 3)
            cv2.putText(img, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        # Exibe a imagem processada (usando matplotlib para compatibilidade local)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        plt.figure(figsize=(10, 10))
        plt.imshow(img_rgb)
        plt.title(f"Predição para {os.path.basename(image_path)}")
        plt.axis('off')
        plt.show()

if __name__ == "__main__":
    # Exemplo de uso: substitua pelo caminho da sua imagem de teste
    # Certifique-se de que a imagem exista para testar
    test_image_path = os.path.join(BASE_DIR, 'data', 'raw', 'valid', 'images', 'endurecimentoTeste.jpeg') # Exemplo
    # Ou use uma imagem de teste real que você tenha
    #test_image_path = "data\raw\valid\images\endurecimentoTeste.jpeg"

    if os.path.exists(test_image_path):
        predict_image(test_image_path)
    else:
        print(f"AVISO: Imagem de teste não encontrada em {test_image_path}. Por favor, forneça um caminho válido para testar a predição.")
        print("Para testar, você pode colocar uma imagem na pasta 'data/raw/valid/images/' ou ajustar o 'test_image_path'.")
