from typing import Optional
from ..database.db_manager import get_connection
from ...domain.entities.produto import Produto

_SELECT = """
    SELECT p.id, p.nome_comercial, p.registro_mapa, p.titular, p.ingrediente_ativo, p.grupo_quimico,
           p.classe, p.formulacao, p.bula_versao, p.fonte_url, p.restricoes,
           i.doenca_id, i.alvo_nome_comum, i.alvo_cientifico, i.dose_valor, i.dose_unidade,
           i.dose_min, i.dose_max, i.dose_base, i.vol_calda, i.calda_min, i.calda_max,
           i.num_aplicacoes, i.intervalo_aplicacoes, i.intervalo_seguranca, i.observacoes
    FROM indicacoes i
    JOIN produtos p ON p.id = i.produto_id
"""


class ProdutoRepository:
    def list_by_doenca(self, doenca_id: int) -> list[Produto]:
        with get_connection() as conn:
            rows = conn.execute(
                _SELECT + " WHERE i.doenca_id = ? ORDER BY p.nome_comercial COLLATE NOCASE, i.id",
                (doenca_id,),
            ).fetchall()
        return [self._from_row(r) for r in rows]

    def get_by_id(self, produto_id: int, doenca_id: Optional[int] = None) -> Optional[Produto]:
        """Retorna o produto com sua indicação (a da doença informada, ou a primeira cadastrada)."""
        sql = _SELECT + " WHERE p.id = ?"
        params = [produto_id]
        if doenca_id is not None:
            sql += " AND i.doenca_id = ?"
            params.append(doenca_id)
        with get_connection() as conn:
            row = conn.execute(sql + " ORDER BY i.id LIMIT 1", params).fetchone()
        if row is None:
            return None
        return self._from_row(row)

    def _from_row(self, row) -> Produto:
        return Produto(**{k: row[k] for k in row.keys()})
