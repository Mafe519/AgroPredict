from flask import Flask, request, jsonify
from ultralytics import YOLO
import numpy as np
import io
from PIL import Image
import os

app = Flask(__name__)

# Configura o caminho para o modelo treinado
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODEL_PATH = os.path.join(BASE_DIR, "runs", "train_passion_fruit", "weights", "best.pt")

model = None

def load_model():
    global model
    try:
        model = YOLO(MODEL_PATH)
        print(f"Modelo carregado com sucesso de: {MODEL_PATH}")
    except Exception as e:
        print(f"Erro ao carregar o modelo: {e}")

@app.before_request
def before_request():
    global model
    if model is None:
        load_model()

@app.route('/predict/', methods=['POST'])
def predict_image():
    if model is None:
        return jsonify({"error": "Modelo não carregado. A API não está pronta."}), 500

    try:
        # Verifica se um arquivo foi enviado
        if 'file' not in request.files:
            return jsonify({"error": "Nenhum arquivo enviado."}), 400

        file = request.files['file']
        if file.filename == '':
            return jsonify({"error": "Arquivo vazio."}), 400

        # Lê a imagem enviada
        image = Image.open(io.BytesIO(file.read())).convert("RGB")
        img_array = np.array(image)

        # Realiza a predição
        results = model.predict(img_array, conf=0.4)

        # Processa os resultados
        predictions = []
        for r in results:
            for box in r.boxes:
                cls_id = int(box.cls[0])
                conf = float(box.conf[0])
                class_name = model.names[cls_id]
                
                predictions.append({
                    "class": class_name,
                    "confidence": conf,
                    "bbox": box.xyxy[0].tolist()  # [x1, y1, x2, y2]
                })

        return jsonify({
            "filename": file.filename,
            "predictions": predictions
        }), 200

    except Exception as e:
        return jsonify({"error": f"Erro durante a predição: {e}"}), 500

@app.route('/health', methods=['GET'])
def health_check():
    if model is not None:
        return jsonify({"status": "ok", "model_loaded": True}), 200
    else:
        return jsonify({"status": "error", "model_loaded": False, "message": "Modelo não carregado"}), 500

if __name__ == '__main__':
    # Para rodar a API localmente, use:
    # python -m flask run --host=0.0.0.0 --port=8000
    # ou
    # python src/api/api_flask.py
    app.run(host='0.0.0.0', port=8000, debug=True)
