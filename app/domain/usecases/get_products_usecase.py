from ..entities.produto import Produto
from ...data.repositories import ProdutoRepository


class GetProductsUseCase:
    def __init__(self):
        self._repo = ProdutoRepository()

    def execute(self, doenca_id: int) -> list[Produto]:
        return self._repo.list_by_doenca(doenca_id)
