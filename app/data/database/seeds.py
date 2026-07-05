"""
Popula o banco com doenças e produtos fitossanitários.
Execute apenas uma vez (verifica se já há dados antes de inserir).
"""
from .db_manager import get_connection, init_db

DOENCAS = [
    {
        "classe_modelo": "fruit_brownspot",
        "nome_comum": "Mancha Parda",
        "nome_cientifico": "Alternaria passiflorae / Alternaria alternata",
        "descricao": (
            "A Mancha Parda é uma das doenças fúngicas mais comuns do maracujazeiro. "
            "Causada por fungos do gênero Alternaria, afeta principalmente frutos, "
            "folhas e ramos, podendo causar perdas significativas na produção."
        ),
        "sintomas": (
            "• Manchas circulares ou irregulares de coloração marrom-escura nos frutos\n"
            "• Lesões com halo amarelado ao redor das manchas\n"
            "• Depressões na casca do fruto nas regiões afetadas\n"
            "• Em folhas: manchas necróticas com centro acinzentado\n"
            "• Queda prematura de frutos em infestações severas"
        ),
        "impactos": (
            "• Redução de até 40% na produtividade em casos severos\n"
            "• Depreciação comercial dos frutos pela aparência\n"
            "• Comprometimento do valor nutricional e da vida útil pós-colheita\n"
            "• Aumento dos custos de produção com tratamentos"
        ),
        "recomendacoes": (
            "• Realizar aplicações preventivas de fungicidas antes dos períodos chuvosos\n"
            "• Efetuar poda de limpeza para eliminar ramos e frutos infectados\n"
            "• Manter boa circulação de ar no pomar através do manejo adequado\n"
            "• Evitar irrigação por aspersão nas horas quentes do dia\n"
            "• Consultar um engenheiro agrônomo para prescrição do receituário"
        ),
    },
    {
        "classe_modelo": "fruit_woodiness",
        "nome_comum": "Endurecimento dos Frutos",
        "nome_cientifico": "Cowpea aphid-borne mosaic virus (CABMV)",
        "descricao": (
            "O Endurecimento dos Frutos (ou Endurecimento do Maracujá) é causado pelo "
            "vírus CABMV, transmitido por pulgões. É considerada a principal doença viral "
            "do maracujazeiro no Brasil, podendo inviabilizar lavouras inteiras."
        ),
        "sintomas": (
            "• Frutos pequenos, deformados e com casca excessivamente dura\n"
            "• Polpa reduzida ou ausente no interior dos frutos\n"
            "• Mosaico e enrugamento nas folhas (clareamento das nervuras)\n"
            "• Bolhosidade e distorção foliar\n"
            "• Ramos com internódios curtos e crescimento anormal"
        ),
        "impactos": (
            "• Frutos impróprios para comercialização in natura e indústria\n"
            "• Perdas de até 100% em lavouras severamente infectadas\n"
            "• Doença sem cura: plantas infectadas devem ser erradicadas\n"
            "• Transmissão rápida por pulgões vetores"
        ),
        "recomendacoes": (
            "• Utilizar mudas certificadas e livres do vírus\n"
            "• Controlar populações de pulgões (vetores do vírus)\n"
            "• Erradicar plantas severamente infectadas imediatamente\n"
            "• Evitar o plantio próximo a lavouras antigas infectadas\n"
            "• Não há controle químico efetivo para o vírus — foco no manejo preventivo\n"
            "• Consultar engenheiro agrônomo para manejo integrado de pragas"
        ),
    },
    {
        "classe_modelo": "fruit_healthy",
        "nome_comum": "Fruto Saudável",
        "nome_cientifico": None,
        "descricao": (
            "O fruto analisado não apresenta sinais visíveis de doenças conhecidas. "
            "Aparenta estar em boas condições fitossanitárias."
        ),
        "sintomas": "Nenhum sintoma identificado.",
        "impactos": "Nenhum impacto negativo detectado.",
        "recomendacoes": (
            "• Manter as práticas culturais preventivas\n"
            "• Realizar monitoramento periódico da lavoura\n"
            "• Manter adubação e irrigação adequadas\n"
            "• Continuar as inspeções visuais regularmente"
        ),
    },
]

# Produtos da planilha mapeados para fruit_brownspot (Mancha Parda / Alternaria)
_PRODUTOS_BROWNSPOT = [
    {
        "nome_comercial": "AMISTAR TOP",
        "ingrediente_ativo": "Azoxistrobina + Difeconazol",
        "grupo_quimico": "Fungicida",
        "dose_valor": "300-600",
        "dose_unidade": "mL/ha",
        "vol_calda": "600 a 1000 L/ha",
        "num_aplicacoes": "4",
        "intervalo_seguranca": "15 dias entre aplicações",
        "observacoes": (
            "Aplicar preventivamente. Se necessário, reaplicar em intervalos de até 15 dias. "
            "Realizar no máximo 4 aplicações."
        ),
    },
    {
        "nome_comercial": "Cantus",
        "ingrediente_ativo": "Boscalida",
        "grupo_quimico": "Fungicida",
        "dose_valor": "800",
        "dose_unidade": "g/ha",
        "vol_calda": "400 L/ha",
        "num_aplicacoes": "3",
        "intervalo_seguranca": "10 dias entre aplicações",
        "observacoes": (
            "Aplicar preventivamente, ou no início dos primeiros sintomas, e repetir se "
            "necessário (máximo 3 vezes), em intervalos de 10 dias, dependendo da evolução da doença."
        ),
    },
    {
        "nome_comercial": "Amistar WG",
        "ingrediente_ativo": "Azoxistrobina (estrobilurina)",
        "grupo_quimico": "Fungicida",
        "dose_valor": "128",
        "dose_unidade": "g/ha",
        "vol_calda": "600-1000 L/ha",
        "num_aplicacoes": "6 por ciclo",
        "intervalo_seguranca": "14 dias entre aplicações",
        "observacoes": "Até 6 aplicações por ciclo.",
    },
    {
        "nome_comercial": "Collis",
        "ingrediente_ativo": "Boscalida + Cresoxim-metílico",
        "grupo_quimico": "Fungicida",
        "dose_valor": "75-120",
        "dose_unidade": "mL/100L",
        "vol_calda": "1000 L/ha",
        "num_aplicacoes": "2",
        "intervalo_seguranca": "15 dias entre aplicações",
        "observacoes": (
            "Iniciar as aplicações preventivamente quando as condições climáticas estiverem "
            "favoráveis ao desenvolvimento da doença, e repetir se necessário, em intervalos "
            "de 15 dias. Não ultrapassar o número de aplicações por ciclo."
        ),
    },
]

# Produtos para fruit_woodiness (Endurecimento — controle do vetor pulgão)
_PRODUTOS_WOODINESS = [
    {
        "nome_comercial": "Kasumin",
        "ingrediente_ativo": "Casugamicina (antibiótico)",
        "grupo_quimico": "Fungicida/Bactericida",
        "dose_valor": "300",
        "dose_unidade": "mL/100L",
        "vol_calda": "conforme recomendação",
        "num_aplicacoes": "6",
        "intervalo_seguranca": "7 dias entre aplicações",
        "observacoes": (
            "Nota: Para o Endurecimento dos Frutos (viral), não existe controle químico direto. "
            "O manejo é preventivo com controle do vetor (pulgão). "
            "As aplicações devem ser preventivas, podendo ser repetidas com intervalos de 7 dias."
        ),
    },
    {
        "nome_comercial": "Timorex Gold",
        "ingrediente_ativo": "Melalduca alternifolia, Extrato de folhas (terpenos)",
        "grupo_quimico": "Fungicida biológico",
        "dose_valor": "1,0 - 1,5",
        "dose_unidade": "L/ha",
        "vol_calda": "600 - 1000 L/ha",
        "num_aplicacoes": "conforme incidência",
        "intervalo_seguranca": "7 a 10 dias entre aplicações",
        "observacoes": (
            "Iniciar as aplicações foliares preventivamente em períodos de condições ambientais "
            "favoráveis. O intervalo das aplicações pode variar entre 7 a 10 dias dependendo das "
            "condições ambientais."
        ),
    },
]


def seed() -> None:
    init_db()
    with get_connection() as conn:
        count = conn.execute("SELECT COUNT(*) FROM doencas").fetchone()[0]
        if count > 0:
            return

        doenca_ids = {}
        for d in DOENCAS:
            cur = conn.execute(
                """INSERT INTO doencas
                   (classe_modelo, nome_comum, nome_cientifico, descricao, sintomas, impactos, recomendacoes)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (
                    d["classe_modelo"],
                    d["nome_comum"],
                    d["nome_cientifico"],
                    d["descricao"],
                    d["sintomas"],
                    d["impactos"],
                    d["recomendacoes"],
                ),
            )
            doenca_ids[d["classe_modelo"]] = cur.lastrowid

        def insert_produtos(produtos, classe):
            did = doenca_ids[classe]
            for p in produtos:
                conn.execute(
                    """INSERT INTO produtos
                       (doenca_id, nome_comercial, ingrediente_ativo, grupo_quimico,
                        dose_valor, dose_unidade, vol_calda, num_aplicacoes,
                        intervalo_seguranca, observacoes)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                    (
                        did,
                        p["nome_comercial"],
                        p["ingrediente_ativo"],
                        p["grupo_quimico"],
                        p["dose_valor"],
                        p["dose_unidade"],
                        p["vol_calda"],
                        p["num_aplicacoes"],
                        p["intervalo_seguranca"],
                        p["observacoes"],
                    ),
                )

        insert_produtos(_PRODUTOS_BROWNSPOT, "fruit_brownspot")
        insert_produtos(_PRODUTOS_WOODINESS, "fruit_woodiness")
        conn.commit()


if __name__ == "__main__":
    seed()
    print("Banco de dados populado com sucesso.")
