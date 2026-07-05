from ..database.db_manager import get_connection
from ...domain.entities.receituario import Receituario


class ReceituarioRepository:
    def save(self, r: Receituario) -> int:
        with get_connection() as conn:
            cur = conn.execute(
                """INSERT INTO receituarios
                   (doenca_id, produto_id, area_ha, data_emissao, caminho_pdf, imagem_path, confianca)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (r.doenca_id, r.produto_id, r.area_ha, r.data_emissao,
                 r.caminho_pdf, r.imagem_path, r.confianca),
            )
            conn.commit()
            return cur.lastrowid

    def update_pdf_path(self, receituario_id: int, caminho_pdf: str) -> None:
        with get_connection() as conn:
            conn.execute(
                "UPDATE receituarios SET caminho_pdf = ? WHERE id = ?",
                (caminho_pdf, receituario_id),
            )
            conn.commit()

    def list_all(self) -> list[Receituario]:
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM receituarios ORDER BY data_emissao DESC"
            ).fetchall()
        return [self._from_row(r) for r in rows]

    def _from_row(self, row) -> Receituario:
        return Receituario(
            id=row["id"],
            doenca_id=row["doenca_id"],
            produto_id=row["produto_id"],
            area_ha=row["area_ha"],
            data_emissao=row["data_emissao"],
            caminho_pdf=row["caminho_pdf"],
            imagem_path=row["imagem_path"],
            confianca=row["confianca"],
        )
