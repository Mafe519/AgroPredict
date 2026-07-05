from dataclasses import dataclass, field
from typing import Optional
from datetime import date


@dataclass
class Receituario:
    doenca_id: int
    produto_id: int
    area_ha: float
    data_emissao: str = field(default_factory=lambda: date.today().isoformat())
    id: Optional[int] = None
    caminho_pdf: Optional[str] = None
    imagem_path: Optional[str] = None
    confianca: Optional[float] = None
