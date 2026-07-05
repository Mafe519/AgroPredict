from typing import Optional
from ..database.db_manager import get_connection
from ...domain.entities.doenca import Doenca


class DoencaRepository:
    def get_by_classe(self, classe_modelo: str) -> Optional[Doenca]:
        with get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM doencas WHERE classe_modelo = ?", (classe_modelo,)
            ).fetchone()
        if row is None:
            return None
        return self._from_row(row)

    def get_by_id(self, doenca_id: int) -> Optional[Doenca]:
        with get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM doencas WHERE id = ?", (doenca_id,)
            ).fetchone()
        if row is None:
            return None
        return self._from_row(row)

    def list_all(self) -> list[Doenca]:
        with get_connection() as conn:
            rows = conn.execute("SELECT * FROM doencas").fetchall()
        return [self._from_row(r) for r in rows]

    def _from_row(self, row) -> Doenca:
        return Doenca(
            id=row["id"],
            classe_modelo=row["classe_modelo"],
            nome_comum=row["nome_comum"],
            nome_cientifico=row["nome_cientifico"],
            descricao=row["descricao"],
            sintomas=row["sintomas"],
            impactos=row["impactos"],
            recomendacoes=row["recomendacoes"],
        )
