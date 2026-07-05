from dataclasses import dataclass
from typing import Optional


@dataclass
class Doenca:
    id: int
    classe_modelo: str
    nome_comum: str
    nome_cientifico: Optional[str]
    descricao: str
    sintomas: str
    impactos: str
    recomendacoes: str
