"""
Aplica ao banco o catálogo de doenças, produtos e indicações.
A operação é repetida apenas quando CATALOGO_VERSAO muda.
"""
from .catalogo import CATALOGO_VERSAO, DOENCAS, INDICACOES, PRODUTOS
from .db_manager import get_connection, init_db


def _upsert(conn, tabela: str, registro: dict) -> None:
    colunas = list(registro)
    marcadores = ", ".join("?" for _ in colunas)
    atualizacao = ", ".join(f"{c} = excluded.{c}" for c in colunas if c != "id")
    conn.execute(
        f"INSERT INTO {tabela} ({', '.join(colunas)}) VALUES ({marcadores}) "
        f"ON CONFLICT(id) DO UPDATE SET {atualizacao}",
        [registro[c] for c in colunas],
    )


def aplicar_catalogo(conn) -> None:
    for doenca in DOENCAS:
        _upsert(conn, "doencas", doenca)
    for produto in PRODUTOS:
        _upsert(conn, "produtos", produto)

    conn.execute("DELETE FROM indicacoes")
    for indicacao in INDICACOES:
        colunas = list(indicacao)
        conn.execute(
            f"INSERT INTO indicacoes ({', '.join(colunas)}) VALUES ({', '.join('?' for _ in colunas)})",
            [indicacao[c] for c in colunas],
        )
    conn.execute(f"PRAGMA user_version = {int(CATALOGO_VERSAO)}")


def seed() -> None:
    init_db()
    with get_connection() as conn:
        versao = conn.execute("PRAGMA user_version").fetchone()[0]
        if versao == CATALOGO_VERSAO:
            return
        aplicar_catalogo(conn)
        conn.commit()


if __name__ == "__main__":
    seed()
    print("Banco de dados atualizado com sucesso.")
