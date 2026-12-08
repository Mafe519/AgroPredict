import sys
import os
from pathlib import Path

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from ultralytics import YOLO
import io
from PIL import Image, ImageOps

# Adiciona o diretório app ao path para acessar o banco de dados
APP_DIR = Path(__file__).parent.parent.parent / "app"
sys.path.insert(0, str(APP_DIR.parent))

from app.data.database.seeds import seed
from app.data.repositories import DoencaRepository, ProdutoRepository

app = FastAPI(
    title="API de Diagnóstico de Doenças do Maracujá",
    version="2.0.0",
)

BASE_DIR = Path(__file__).parent.parent.parent
MODEL_PATH = BASE_DIR / "runs" / "train_baseline_grouped" / "weights" / "best.pt"

model = None
doenca_repo = DoencaRepository()
produto_repo = ProdutoRepository()

TRADUCOES = {
    "fruit_brownspot": "Mancha Parda",
    "fruit_woodiness": "Endurecimento dos Frutos",
    "fruit_healthy":   "Fruto Saudável",
}

MENSAGEM_SEM_DETECCAO = (
    "Nenhum fruto foi detectado na imagem. Tente outra foto, com o fruto "
    "centralizado, nítido e bem iluminado."
)


@app.on_event("startup")
async def startup():
    global model
    seed()
    try:
        model = YOLO(str(MODEL_PATH))
        print(f"Modelo carregado: {MODEL_PATH}")
    except Exception as e:
        print(f"Aviso: modelo não carregado — {e}")


@app.get("/health")
async def health_check():
    return {"status": "ok", "model_loaded": model is not None}


@app.post("/predict/")
async def predict_image(file: UploadFile = File(...)):
    if model is None:
        raise HTTPException(status_code=503, detail="Modelo não carregado.")

    contents = await file.read()
    try:
        image = ImageOps.exif_transpose(Image.open(io.BytesIO(contents))).convert("RGB")
    except Exception:
        raise HTTPException(status_code=400, detail="Arquivo de imagem inválido.")

    # A imagem é passada como PIL (RGB); um array NumPy seria interpretado como BGR pela Ultralytics.
    results = model.predict(image, conf=0.25, iou=0.45, imgsz=640, agnostic_nms=True, verbose=False)

    predictions = []
    for r in results:
        for box in r.boxes:
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            classe = model.names[cls_id]
            doenca = doenca_repo.get_by_classe(classe)

            pred = {
                "classe": classe,
                "nome_comum": TRADUCOES.get(classe, classe),
                "confianca": round(conf, 4),
                "bbox": box.xyxy[0].tolist(),
                "doenca_id": doenca.id if doenca else None,
            }
            predictions.append(pred)

    # A ausência de detecção não indica fruto saudável: o fruto pode não ter sido localizado.
    return JSONResponse(content={
        "filename": file.filename,
        "detectado": bool(predictions),
        "mensagem": None if predictions else MENSAGEM_SEM_DETECCAO,
        "predictions": predictions,
    })


@app.get("/doencas/{classe}/info")
async def get_doenca_info(classe: str):
    doenca = doenca_repo.get_by_classe(classe)
    if doenca is None:
        raise HTTPException(status_code=404, detail="Doença não encontrada.")
    return {
        "id": doenca.id,
        "classe_modelo": doenca.classe_modelo,
        "nome_comum": doenca.nome_comum,
        "nome_cientifico": doenca.nome_cientifico,
        "descricao": doenca.descricao,
        "sintomas": doenca.sintomas,
        "impactos": doenca.impactos,
        "recomendacoes": doenca.recomendacoes,
        "tipo_agente": doenca.tipo_agente,
        "condicoes_favoraveis": doenca.condicoes_favoraveis,
        "controle_cultural": doenca.controle_cultural,
        "fonte": doenca.fonte,
    }


@app.get("/doencas/{doenca_id}/produtos")
async def get_produtos_por_doenca(doenca_id: int):
    produtos = produto_repo.list_by_doenca(doenca_id)
    return {
        "doenca_id": doenca_id,
        "total": len(produtos),
        "produtos": [
            {
                "id": p.id,
                "nome_comercial": p.nome_comercial,
                "ingrediente_ativo": p.ingrediente_ativo,
                "grupo_quimico": p.grupo_quimico,
                "dose_valor": p.dose_valor,
                "dose_unidade": p.dose_unidade,
                "vol_calda": p.vol_calda,
                "num_aplicacoes": p.num_aplicacoes,
                "intervalo_aplicacoes": p.intervalo_aplicacoes,
                "intervalo_seguranca": p.intervalo_seguranca,
                "alvo_nome_comum": p.alvo_nome_comum,
                "alvo_cientifico": p.alvo_cientifico,
                "registro_mapa": p.registro_mapa,
                "bula_versao": p.bula_versao,
                "restricoes": p.restricoes,
                "observacoes": p.observacoes,
            }
            for p in produtos
        ],
    }
