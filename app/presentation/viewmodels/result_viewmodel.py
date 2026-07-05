from dataclasses import dataclass, field
from typing import Optional
from ...domain.entities.doenca import Doenca
from ...domain.entities.produto import Produto


@dataclass
class ResultViewModel:
    imagem_path: str = ""
    classe: str = ""
    nome_comum: str = ""
    confianca: float = 0.0
    doenca: Optional[Doenca] = None
    produtos: list = field(default_factory=list)
    erro: Optional[str] = None
    carregando: bool = False

    @property
    def confianca_pct(self) -> str:
        return f"{self.confianca * 100:.1f}%"

    @property
    def is_saudavel(self) -> bool:
        return self.classe == "fruit_healthy"

    @property
    def tem_produtos(self) -> bool:
        return len(self.produtos) > 0
