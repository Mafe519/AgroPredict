from dataclasses import dataclass
from typing import Optional


@dataclass
class Doenca:
    id: int
    classe_modelo: Optional[str]
    nome_comum: str
    nome_cientifico: Optional[str]
    descricao: Optional[str]
    sintomas: Optional[str]
    impactos: Optional[str]
    recomendacoes: Optional[str]
    tipo_agente: Optional[str] = None
    condicoes_favoraveis: Optional[str] = None
    controle_cultural: Optional[str] = None
    controle_quimico: Optional[str] = None
    controle_biologico: Optional[str] = None
    observacoes: Optional[str] = None
    fonte: Optional[str] = None
