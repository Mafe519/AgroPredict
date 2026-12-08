from dataclasses import dataclass
from typing import Optional
import httpx

from ..entities.doenca import Doenca
from ..entities.produto import Produto
from ...data.repositories import DoencaRepository, ProdutoRepository


@dataclass
class PredictionResult:
    classe: str
    nome_comum: str
    confianca: float
    doenca: Optional[Doenca]
    produtos: list[Produto]
    bbox: Optional[list]


class PredictDiseaseUseCase:
    def __init__(self, api_base_url: str):
        self._url = api_base_url.rstrip("/")
        self._doenca_repo = DoencaRepository()
        self._produto_repo = ProdutoRepository()

    def execute(self, image_path: str) -> PredictionResult:
        with open(image_path, "rb") as f:
            image_bytes = f.read()

        filename = image_path.split("/")[-1].split("\\")[-1]
        content_type = "image/jpeg" if filename.lower().endswith((".jpg", ".jpeg")) else "image/png"

        with httpx.Client(timeout=30.0) as client:
            response = client.post(
                f"{self._url}/predict/",
                files={"file": (filename, image_bytes, content_type)},
            )
            response.raise_for_status()

        data = response.json()
        predictions = data.get("predictions", [])

        if not predictions:
            raise ValueError(data.get("mensagem") or "Nenhum fruto foi detectado na imagem.")

        # Pega a predição com maior confiança
        top = max(predictions, key=lambda p: p["confianca"])

        doenca = self._doenca_repo.get_by_classe(top["classe"])
        produtos = self._produto_repo.list_by_doenca(doenca.id) if doenca else []

        return PredictionResult(
            classe=top["classe"],
            nome_comum=top["nome_comum"],
            confianca=top["confianca"],
            doenca=doenca,
            produtos=produtos,
            bbox=top.get("bbox"),
        )
