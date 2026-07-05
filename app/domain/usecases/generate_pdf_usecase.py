import os
from datetime import date
from pathlib import Path

from ..entities.doenca import Doenca
from ..entities.produto import Produto
from ..entities.receituario import Receituario
from ...data.repositories import ReceituarioRepository


class GeneratePDFUseCase:
    def __init__(self, output_dir: str):
        self._output_dir = Path(output_dir)
        self._output_dir.mkdir(parents=True, exist_ok=True)
        self._repo = ReceituarioRepository()

    def execute(
        self,
        doenca: Doenca,
        produto: Produto,
        area_ha: float,
        imagem_path: str,
        confianca: float,
    ) -> str:
        from ...services.pdf_service import PDFService

        hoje = date.today()
        nome_arquivo = f"receituario_{doenca.classe_modelo}_{hoje.isoformat()}.pdf"
        caminho_pdf = str(self._output_dir / nome_arquivo)

        receituario = Receituario(
            doenca_id=doenca.id,
            produto_id=produto.id,
            area_ha=area_ha,
            data_emissao=hoje.isoformat(),
            imagem_path=imagem_path,
            confianca=confianca,
        )
        rec_id = self._repo.save(receituario)

        pdf_service = PDFService()
        pdf_service.gerar_receituario(
            caminho_saida=caminho_pdf,
            doenca=doenca,
            produto=produto,
            area_ha=area_ha,
            data_emissao=hoje,
            confianca=confianca,
        )

        self._repo.update_pdf_path(rec_id, caminho_pdf)
        return caminho_pdf
