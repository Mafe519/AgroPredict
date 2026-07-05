from typing import Optional
from ..database.db_manager import get_connection
from ...domain.entities.produto import Produto


class ProdutoRepository:
    def list_by_doenca(self, doenca_id: int) -> list[Produto]:
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM produtos WHERE doenca_id = ?", (doenca_id,)
            ).fetchall()
        return [self._from_row(r) for r in rows]

    def get_by_id(self, produto_id: int) -> Optional[Produto]:
        with get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM produtos WHERE id = ?", (produto_id,)
            ).fetchone()
        if row is None:
            return None
        return self._from_row(row)

    def _from_row(self, row) -> Produto:
        return Produto(
            id=row["id"],
            doenca_id=row["doenca_id"],
            nome_comercial=row["nome_comercial"],
            ingrediente_ativo=row["ingrediente_ativo"],
            grupo_quimico=row["grupo_quimico"],
            dose_valor=row["dose_valor"],
            dose_unidade=row["dose_unidade"],
            vol_calda=row["vol_calda"],
            num_aplicacoes=row["num_aplicacoes"],
            intervalo_seguranca=row["intervalo_seguranca"],
            observacoes=row["observacoes"],
        )
