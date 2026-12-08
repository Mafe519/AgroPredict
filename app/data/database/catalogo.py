"""
Catálogo fitossanitário do maracujazeiro.

Fontes:
- Doenças: planilha de conhecimento construída a partir do Manual de Fitopatologia, v. 2.
- Produtos e indicações: bulas registradas no MAPA/AGROFIT, nas versões indicadas em cada produto.

Os alvos, doses e intervalos das indicações seguem o texto da bula. Alterar CATALOGO_VERSAO
faz o catálogo ser reaplicado ao banco na próxima inicialização.
"""

CATALOGO_VERSAO = 2

FONTE_MANUAL = "Manual de Fitopatologia, v. 2 (planilha de conhecimento do projeto)"
FONTE_BULA = "Alvo indicado em bula registrada no MAPA; sem ficha na planilha de conhecimento"


def _ficha(id_, nome, agente, tipo, sintomas, condicoes, cultural, quimico, biologico, observacoes):
    """Doença cadastrada para consulta, sem classe correspondente no modelo de detecção."""
    return {
        "id": id_,
        "classe_modelo": None,
        "nome_comum": nome,
        "nome_cientifico": agente,
        "tipo_agente": tipo,
        "descricao": f"Agente causal: {agente}.",
        "sintomas": sintomas,
        "impactos": observacoes,
        "recomendacoes": cultural,
        "condicoes_favoraveis": condicoes,
        "controle_cultural": cultural,
        "controle_quimico": quimico,
        "controle_biologico": biologico,
        "observacoes": observacoes,
        "fonte": FONTE_MANUAL,
    }


def _alvo_bula(id_, nome, agente, tipo, sintomas=None):
    """Doença presente em bula, mas ausente da planilha de conhecimento."""
    return {
        "id": id_,
        "classe_modelo": None,
        "nome_comum": nome,
        "nome_cientifico": agente,
        "tipo_agente": tipo,
        "descricao": f"Agente causal: {agente}.",
        "sintomas": sintomas,
        "impactos": None,
        "recomendacoes": "Consultar um engenheiro agrônomo e a bula do produto.",
        "condicoes_favoraveis": None,
        "controle_cultural": None,
        "controle_quimico": None,
        "controle_biologico": None,
        "observacoes": None,
        "fonte": FONTE_BULA,
    }


DOENCAS = [
    {
        "id": 1,
        "classe_modelo": "fruit_brownspot",
        "nome_comum": "Mancha Parda",
        "nome_cientifico": "Alternaria passiflorae / Alternaria alternata",
        "tipo_agente": "Fungo",
        "descricao": (
            "Doença fúngica também conhecida como mancha-de-alternária, causada no Brasil por "
            "Alternaria passiflorae e Alternaria alternata. É favorecida por temperatura e umidade "
            "elevadas, e o patógeno é disseminado pela água da chuva ou da irrigação e pelo vento."
        ),
        "sintomas": (
            "• Nos frutos: lesões pequenas, deprimidas e de cor marrom, a partir do início da maturação\n"
            "• As lesões dos frutos não afetam a polpa\n"
            "• Nas folhas: manchas pardas circulares, com halo amarelado, que podem coalescer\n"
            "• Nos ramos: manchas elípticas castanhas que depois escurecem"
        ),
        "impactos": (
            "• Depreciação comercial dos frutos, podendo inviabilizar sua venda\n"
            "• Queda de folhas, com exposição dos frutos ao sol e a queimaduras\n"
            "• Pode tornar-se severa sob temperatura e umidade elevadas"
        ),
        "recomendacoes": (
            "• Adotar espaçamentos mais largos e podar ramos e frutos secos\n"
            "• Eliminar restos culturais e favorecer a aeração do pomar\n"
            "• Evitar molhar a folhagem\n"
            "• Usar fungicidas somente conforme a bula e o receituário de engenheiro agrônomo"
        ),
        "condicoes_favoraveis": "Alta umidade e temperaturas elevadas.",
        "controle_cultural": (
            "Evitar molhar a folhagem; eliminar restos culturais; remover folhas doentes; favorecer aeração."
        ),
        "controle_quimico": "Fungicidas cúpricos, protetores e de contato (ditiocarbamatos, cobre).",
        "controle_biologico": None,
        "observacoes": (
            "Reúne as fichas Mancha de Alternaria (A. passiflorae) e Mancha Parda (A. alternata). "
            "Frequentemente confundida com septoriose; afeta folhas velhas."
        ),
        "fonte": FONTE_MANUAL + "; Viana et al. (2003)",
    },
    {
        "id": 2,
        "classe_modelo": "fruit_woodiness",
        "nome_comum": "Endurecimento dos Frutos",
        "nome_cientifico": "Cowpea aphid-borne mosaic virus (CABMV) / Passionfruit woodiness virus (PWV)",
        "tipo_agente": "Vírus",
        "descricao": (
            "Virose considerada a mais importante do maracujazeiro, atribuída ao CABMV e registrada "
            "no AGROFIT como PWV. É disseminada principalmente por pulgões, por mudas contaminadas "
            "e por ferramentas de poda e desbrota."
        ),
        "sintomas": (
            "• Frutos deformados, rugosos e de tamanho reduzido\n"
            "• Mesocarpo endurecido e espessado\n"
            "• Folhas com mosaico, bolhosidades e deformações\n"
            "• Plantas com porte e produtividade reduzidos"
        ),
        "impactos": (
            "• Redução da produtividade e depreciação dos frutos\n"
            "• Não existe produto que cure uma planta com vírus"
        ),
        "recomendacoes": (
            "• Utilizar mudas sadias, produzidas em telados ou estufas\n"
            "• Arrancar e destruir as plantas doentes\n"
            "• Eliminar plantas daninhas hospedeiras do vírus e do pulgão\n"
            "• Desinfetar as ferramentas de poda e desbrota\n"
            "• Não há produto indicado para a doença no AGROFIT; consultar um engenheiro agrônomo"
        ),
        "condicoes_favoraveis": "Alta umidade e presença de insetos vetores (pulgões).",
        "controle_cultural": "Eliminar plantas doentes; controle de vetores; evitar proximidade de plantas hospedeiras.",
        "controle_quimico": "Inseticidas para vetores (neonicotinóides, piretroides).",
        "controle_biologico": "Cultivares tolerantes.",
        "observacoes": "Pode ocorrer coinfecção com CMV (mosaico do pepino).",
        "fonte": FONTE_MANUAL + "; Machado et al. (2017); Viana et al. (2003)",
    },
    {
        "id": 3,
        "classe_modelo": "fruit_healthy",
        "nome_comum": "Fruto Saudável",
        "nome_cientifico": None,
        "tipo_agente": None,
        "descricao": (
            "A análise não indicou sintomas visíveis das doenças reconhecidas pelo sistema. "
            "Esse resultado não exclui infecções sem sintomas ou outras doenças."
        ),
        "sintomas": "Nenhum sintoma identificado na imagem.",
        "impactos": "Nenhum impacto identificado na imagem.",
        "recomendacoes": (
            "• Manter as práticas culturais preventivas\n"
            "• Realizar monitoramento periódico da lavoura\n"
            "• Manter adubação e irrigação adequadas\n"
            "• Continuar as inspeções visuais regularmente"
        ),
        "condicoes_favoraveis": None,
        "controle_cultural": None,
        "controle_quimico": None,
        "controle_biologico": None,
        "observacoes": None,
        "fonte": None,
    },
    _ficha(4, "Antracnose", "Colletotrichum gloeosporioides", "Fungo",
           "Manchas escuras em folhas, flores e frutos; podridão; queda prematura dos frutos.",
           "Alta umidade e temperatura entre 25–28 °C.",
           "Eliminar frutos doentes; podas de limpeza; evitar irrigação por aspersão.",
           "Fungicidas à base de cobre, estrobilurinas ou ditiocarbamatos.",
           "Uso de mudas sadias e cultivares tolerantes.",
           "Doença comum e agressiva em períodos chuvosos."),
    _ficha(5, "Verrugose (Cladosporiose)", "Cladosporium herbarum / Cladosporium sp.", "Fungo",
           "Verrugas e deformações em folhas e frutos; manchas elevadas, rugosas e ásperas.",
           "Climas úmidos, quentes e pouco ventilados.",
           "Retirar e destruir frutos doentes; podas sanitárias; evitar irrigação por aspersão.",
           "Fungicidas cúpricos e protetores de contato.",
           None,
           "Reúne as fichas Verrugose e Cladosporiose. Evitar excesso de umidade nas folhas."),
    _ficha(6, "Superbrotamento", "Vírus do superbrotamento do maracujazeiro", "Vírus",
           "Superbrotamento, ramos eretos, folhas pequenas e deformadas, flores anômalas.",
           "Regiões quentes e secas com presença de vetores.",
           "Erradicar plantas infectadas; controle de insetos vetores.",
           "Inseticidas sistêmicos para controle de cigarrinhas e pulgões.",
           None,
           "Reduz drasticamente a produção e a vida útil da planta."),
    _ficha(7, "Mancha de Fusarium", "Fusarium solani", "Fungo",
           "Lesões escuras no caule e frutos; podridão seca.",
           "Solos úmidos e quentes.",
           "Desinfetar ferramentas e substrato; rotação de culturas.",
           "Fungicidas sistêmicos (carbendazim, tiofanato-metílico).",
           None,
           "Sobrevive no solo; pode causar podridão do colo."),
    _ficha(8, "Meloidoginose (Nematoide-das-galhas)", "Meloidogyne incognita", "Nematoide",
           "Galhas nas raízes, murcha e nanismo.",
           "Solos arenosos e úmidos.",
           "Rotação de culturas; uso de mudas sadias.",
           "Nematicidas registrados (fluensulfone, abamectina).",
           "Cultivares resistentes.",
           "Provoca fraqueza e morte precoce da planta."),
    _ficha(9, "Oídio", "Oidium passiflorae", "Fungo",
           "Pó branco nas folhas e frutos; queda prematura das folhas.",
           "Climas secos e temperaturas amenas.",
           "Favorecer ventilação; evitar adensamento.",
           "Fungicidas à base de enxofre ou triazóis.",
           None,
           "Favorecido por baixa umidade."),
    _ficha(10, "Clareamento das Nervuras (Enfezamento)", "Candidatus Phytoplasma sp.", "Fitoplasma",
           "Clareamento das nervuras, folhas deformadas e engrossadas, superbrotamento.",
           "Presença de insetos vetores (cigarrinhas).",
           "Eliminar plantas doentes; controle de vetores.",
           "Inseticidas sistêmicos (acetamiprido, tiametoxam).",
           None,
           "Transmitido por vetores; causa deformações severas."),
    _ficha(11, "Canela-preta / Podridão-mole", "Erwinia carotovora", "Bactéria",
           "Escurecimento e amolecimento do caule (coloração preta).",
           "Alta umidade e ferimentos.",
           "Evitar ferimentos; controle de irrigação.",
           "Bactericidas cúpricos.",
           None,
           "Atinge colo e base da planta."),
    _ficha(12, "Gomose", "Fusarium spp. / Phytophthora spp.", "Fungo / oomiceto",
           "Exsudação de goma no caule; murcha e podridão.",
           "Solos encharcados e ferimentos.",
           "Melhorar drenagem; evitar excesso de água.",
           "Fungicidas sistêmicos específicos (metalaxil, fosetil-Al).",
           None,
           "Causa murcha e morte da planta."),
    _ficha(13, "Requeima", "Phytophthora nicotianae", "Oomiceto",
           "Manchas aquosas e escurecimento em folhas e frutos.",
           "Climas chuvosos e úmidos.",
           "Drenagem adequada; rotação de culturas.",
           "Fungicidas sistêmicos (metalaxil, fosetil-Al).",
           None,
           "Causa podridão de frutos e folhas."),
    _ficha(14, "Mancha de Cercospora", "Cercospora passiflorae / Pseudocercospora passiflorae", "Fungo",
           "Manchas pequenas, arredondadas, de cor castanha a cinza.",
           "Alta umidade.",
           "Retirar folhas afetadas; boa ventilação.",
           "Fungicidas protetores (mancozebe, clorotalonil).",
           None,
           "Reduz área foliar e fotossíntese."),
    _ficha(15, "Nematoide-reniforme", "Rotylenchulus reniformis", "Nematoide",
           "Murcha, clorose e redução do crescimento.",
           "Solos arenosos e úmidos.",
           "Rotação de culturas; solarização.",
           "Nematicidas biológicos ou químicos.",
           "Cultivares tolerantes.",
           "Afeta o sistema radicular."),
    _ficha(16, "Podridão das Raízes", "Fusarium spp. / Rhizoctonia spp.", "Fungo",
           "Escurecimento e apodrecimento das raízes; murcha.",
           "Solos mal drenados.",
           "Drenagem e desinfestação do solo.",
           "Fungicidas sistêmicos.",
           None,
           "Reduz absorção de nutrientes e causa morte da planta."),
    _ficha(17, "Septoriose (Mancha de Septoria)", "Septoria passiflorae", "Fungo",
           "Manchas pequenas marrons com centro claro nas folhas.",
           "Alta umidade.",
           "Remover folhas infectadas; evitar irrigação aérea.",
           "Fungicidas protetores (mancozebe, cobre).",
           None,
           "Muito comum em viveiros e folhas velhas."),
    _alvo_bula(18, "Bacteriose (Mancha-bacteriana-oleosa)", "Xanthomonas campestris pv. passiflorae", "Bactéria",
               "Manchas angulares e translúcidas nas folhas; manchas oleosas marrons nos frutos maduros."),
    _alvo_bula(19, "Mofo-branco", "Sclerotinia sclerotiorum", "Fungo"),
    _alvo_bula(20, "Crestamento-foliar", "Phytophthora cinnamomi", "Oomiceto"),
    _alvo_bula(21, "Podridão-da-haste", "Lasiodiplodia theobromae", "Fungo"),
    _alvo_bula(22, "Sarna", "Asperisporium caricae", "Fungo"),
]

_AGROFIT = "https://agrofit.agricultura.gov.br/agrofit_cons/!ap_produto_form_detalhe_cons?p_id_produto_formulado_tecnico={}&p_tipo_janela=NEW"
_AGROFIT_GERAL = "https://agrofit.agricultura.gov.br/agrofit_cons/principal_agrofit_cons"

PRODUTOS = [
    {"id": 1, "nome_comercial": "AMISTAR TOP", "registro_mapa": "03809", "titular": "Syngenta Proteção de Cultivos Ltda.",
     "ingrediente_ativo": "Azoxistrobina (200 g/L) + Difenoconazol (125 g/L)", "grupo_quimico": "Estrobilurina + Triazol",
     "classe": "Fungicida sistêmico", "formulacao": "SC", "bula_versao": "13/07/2026", "fonte_url": _AGROFIT.format(9545), "restricoes": None},
    {"id": 2, "nome_comercial": "Cantus", "registro_mapa": "07503", "titular": "BASF Agricultural Solutions Brasil Ltda.",
     "ingrediente_ativo": "Boscalida (500 g/kg)", "grupo_quimico": "Anilida",
     "classe": "Fungicida sistêmico", "formulacao": "WG", "bula_versao": "Rev. 17, 30/04/2026", "fonte_url": _AGROFIT.format(7897), "restricoes": None},
    {"id": 3, "nome_comercial": "Amistar WG", "registro_mapa": "01305", "titular": "Syngenta Proteção de Cultivos Ltda.",
     "ingrediente_ativo": "Azoxistrobina (500 g/kg)", "grupo_quimico": "Estrobilurina",
     "classe": "Fungicida", "formulacao": "WG", "bula_versao": "13/08/2026", "fonte_url": _AGROFIT.format(8288), "restricoes": None},
    {"id": 4, "nome_comercial": "Collis", "registro_mapa": "01804", "titular": "BASF Agricultural Solutions Brasil Ltda.",
     "ingrediente_ativo": "Boscalida (200 g/L) + Cresoxim-metílico (100 g/L)", "grupo_quimico": "Anilida + Estrobilurina",
     "classe": "Fungicida sistêmico", "formulacao": "SC", "bula_versao": "Rev. 15, 28/04/2026", "fonte_url": _AGROFIT.format(7874), "restricoes": None},
    {"id": 5, "nome_comercial": "Adiconstar", "registro_mapa": "16625", "titular": "Rainbow Defensivos Agrícolas Ltda.",
     "ingrediente_ativo": "Azoxistrobina (200 g/L) + Difenoconazol (125 g/L) + Etilenoglicol (55,3 g/L)", "grupo_quimico": "Estrobilurina + Triazol + Álcool",
     "classe": "Fungicida sistêmico", "formulacao": "SC", "bula_versao": "Rev. 14/10/2026", "fonte_url": _AGROFIT.format(16712), "restricoes": None},
    {"id": 6, "nome_comercial": "Airone", "registro_mapa": "11118", "titular": "Gowan Produtos Agrícolas Ltda.",
     "ingrediente_ativo": "Oxicloreto de cobre (239,4 g/L) + Hidróxido de cobre (223,0 g/L)", "grupo_quimico": "Inorgânico (cobre)",
     "classe": "Fungicida e bactericida protetor, de contato", "formulacao": "SC", "bula_versao": "Arquivo de 08/09/2025", "fonte_url": _AGROFIT.format(8989), "restricoes": None},
    {"id": 7, "nome_comercial": "Atak", "registro_mapa": "23718", "titular": "Prentiss Química Ltda.",
     "ingrediente_ativo": "Tebuconazol (200 g/L)", "grupo_quimico": "Triazol",
     "classe": "Fungicida de ação sistêmica", "formulacao": "EC", "bula_versao": "06/10/2026", "fonte_url": _AGROFIT.format(10085), "restricoes": None},
    {"id": 8, "nome_comercial": "Orthocide 500", "registro_mapa": "0198608", "titular": "UPL do Brasil Indústria e Comércio de Insumos Agropecuários S.A.",
     "ingrediente_ativo": "Captana (500 g/kg)", "grupo_quimico": "Dicarboximida",
     "classe": "Fungicida", "formulacao": "WP", "bula_versao": "17/06/2026", "fonte_url": _AGROFIT.format(5156), "restricoes": None},
    {"id": 9, "nome_comercial": "Revus", "registro_mapa": "10308", "titular": "Syngenta Proteção de Cultivos Ltda.",
     "ingrediente_ativo": "Mandipropamida (250 g/L)", "grupo_quimico": "Éter mandelamida",
     "classe": "Fungicida", "formulacao": "SC", "bula_versao": "28/04/2025", "fonte_url": "https://revistacultivar.com.br/pesticida/revus", "restricoes": None},
    {"id": 10, "nome_comercial": "Unix 750 WG", "registro_mapa": "08999", "titular": "Syngenta Proteção de Cultivos Ltda.",
     "ingrediente_ativo": "Ciprodinil (750 g/kg)", "grupo_quimico": "Anilinopirimidina",
     "classe": "Fungicida sistêmico", "formulacao": "WG", "bula_versao": "27/03/2026", "fonte_url": _AGROFIT_GERAL, "restricoes": None},
    {"id": 11, "nome_comercial": "Kasumin", "registro_mapa": "01648702", "titular": "UPL do Brasil Indústria e Comércio de Insumos Agropecuários S.A.",
     "ingrediente_ativo": "Casugamicina (20 g/L) + Monoetilenoglicol (50 g/L)", "grupo_quimico": "Antibiótico + Álcool glicólico",
     "classe": "Fungicida e bactericida", "formulacao": "SL", "bula_versao": "25/02/2026", "fonte_url": _AGROFIT_GERAL,
     "restricoes": "Restrição temporária de uso no Paraná para maracujá: não pode ser recomendado ou receitado nesse estado."},
    {"id": 12, "nome_comercial": "Timorex Gold", "registro_mapa": "22116", "titular": "Stockton-Agrimor do Brasil Ltda.",
     "ingrediente_ativo": "Extrato de Melaleuca alternifolia (222,5 g/L)", "grupo_quimico": "Grupo F7 (extrato vegetal)",
     "classe": "Fungicida e bactericida de contato e mesostêmico", "formulacao": "EC", "bula_versao": "20/02/2021", "fonte_url": "https://revistacultivar.com.br/pesticida/timorex-gold",
     "restricoes": "Restrição de uso no Paraná para a cultura do maracujá."},
    {"id": 13, "nome_comercial": "Flutrigran", "registro_mapa": "26326", "titular": "SM Agrocare Brasil Importação, Comércio e Serviços Agrícolas Ltda.",
     "ingrediente_ativo": "Flutriafol (750 g/kg)", "grupo_quimico": "Triazol",
     "classe": "Fungicida", "formulacao": "WG", "bula_versao": "14/07/2026", "fonte_url": _AGROFIT_GERAL, "restricoes": None},
    {"id": 14, "nome_comercial": "Miravis Maxx", "registro_mapa": "24626", "titular": "Syngenta Proteção de Cultivos Ltda.",
     "ingrediente_ativo": "Pidiflumetofem (75 g/L) + Azoxistrobina (125 g/L) + Difenoconazol (125 g/L)", "grupo_quimico": "Pirazol carboxamida + Estrobilurina + Triazol",
     "classe": "Fungicida sistêmico", "formulacao": "SC", "bula_versao": "13/07/2026", "fonte_url": _AGROFIT_GERAL, "restricoes": None},
]

_OBS_TOP = (
    "Iniciar preventivamente. Se necessário, reaplicar em intervalos de até 14 dias. Realizar no máximo "
    "4 aplicações por ciclo. Se forem necessárias mais aplicações, complementar com fungicidas de outros grupos químicos."
)
_OBS_WG = (
    "Dose de 16 g/100 L de água ou 128 g/ha. Iniciar preventivamente. Se necessário, reaplicar em intervalos de até "
    "14 dias. Realizar no máximo 4 aplicações por ciclo. Adicionar espalhante adesivo recomendado pelo fabricante a "
    "0,025% do volume de calda."
)
_OBS_CANTUS = (
    "Iniciar preventivamente ou no início dos primeiros sintomas e repetir se necessário (máximo de 3 vezes), "
    "em intervalos de 10 dias, conforme a evolução da doença."
)
_OBS_AIRONE = (
    "Aplicar preventivamente, repetindo com intervalos de 18 a 30 dias. Em condições favoráveis ao patógeno, "
    "aplicar com intervalo menor e maior dose. Aplicação aérea: 30 a 40 L/ha."
)
_OBS_ATAK = "Iniciar no aparecimento dos primeiros sintomas. Realizar no máximo 3 aplicações, com intervalos de 15 dias."
_OBS_ORTHO = (
    "Iniciar preventivamente no início do florescimento ou no aparecimento dos primeiros sintomas, repetindo se "
    "necessário em intervalos de 7 dias. Utilizar a maior dose em situações favoráveis à doença. Máximo de 3 aplicações por ciclo."
)
_OBS_UNIX = (
    "Iniciar preventivamente ou no início dos primeiros sintomas, reaplicando se necessário em intervalos de até 14 dias. "
    "Máximo de 4 aplicações por ciclo. Doses menores sob baixa pressão da doença. Aplicação aérea: 20 a 40 L/ha."
)
_OBS_FLUT = (
    "Dose, unidade (g/kg) e alvo transcritos como constam na bula. A quantidade não é calculada automaticamente; "
    "confirmar a dose com um engenheiro agrônomo."
)


def _ind(produto, doenca, nome, cientifico, dose, unidade, dmin, dmax, base, calda, cmin, cmax, n, intervalo, carencia, obs):
    return {
        "produto_id": produto, "doenca_id": doenca, "alvo_nome_comum": nome, "alvo_cientifico": cientifico,
        "dose_valor": dose, "dose_unidade": unidade, "dose_min": dmin, "dose_max": dmax, "dose_base": base,
        "vol_calda": calda, "calda_min": cmin, "calda_max": cmax, "num_aplicacoes": n,
        "intervalo_aplicacoes": intervalo, "intervalo_seguranca": carencia, "observacoes": obs,
    }


INDICACOES = [
    # AMISTAR TOP
    _ind(1, 1, "Mancha-de-alternaria", "Alternaria alternata", "300 a 600", "mL/ha", 300, 600, "ha", "600 a 1.000 L/ha", 600, 1000, "4 por ciclo", "até 14 dias", "7 dias", _OBS_TOP),
    _ind(1, 4, "Antracnose", "Colletotrichum gloeosporioides", "300 a 600", "mL/ha", 300, 600, "ha", "600 a 1.000 L/ha", 600, 1000, "4 por ciclo", "até 14 dias", "7 dias", _OBS_TOP),
    _ind(1, 14, "Mancha-de-cercospora", "Pseudocercospora passiflorae", "300 a 600", "mL/ha", 300, 600, "ha", "600 a 1.000 L/ha", 600, 1000, "4 por ciclo", "até 14 dias", "7 dias", _OBS_TOP),
    _ind(1, 5, "Verrugose", "Cladosporium herbarum", "400", "mL/ha", 400, 400, "ha", "800 L/ha", 800, 800, "6", "14 dias", "7 dias",
         "Iniciar preventivamente quando as condições forem favoráveis à doença, a partir do início da frutificação. Máximo de 6 aplicações, com intervalo de 14 dias."),
    # Cantus
    _ind(2, 1, "Mancha Parda", "Alternaria alternata", "800", "g/ha", 800, 800, "ha", "400 L/ha", 400, 400, "3", "10 dias", "7 dias", _OBS_CANTUS),
    _ind(2, 16, "Podridão das raízes", "Sclerotinia sclerotiorum", "800", "g/ha", 800, 800, "ha", "400 L/ha", 400, 400, "3", "10 dias", "7 dias", _OBS_CANTUS),
    # Amistar WG
    _ind(3, 1, "Mancha-de-alternaria", "Alternaria passiflorae", "128", "g/ha", 128, 128, "ha", "600 a 1.000 L/ha", 600, 1000, "4 por ciclo", "até 14 dias", "3 dias", _OBS_WG),
    _ind(3, 4, "Antracnose", "Colletotrichum gloeosporioides", "128", "g/ha", 128, 128, "ha", "600 a 1.000 L/ha", 600, 1000, "4 por ciclo", "até 14 dias", "3 dias", _OBS_WG),
    # Collis
    _ind(4, 1, "Alternaria", "Alternaria passiflora", "75 a 120", "mL/100L", 75, 120, "100L", "1.000 L/ha", 1000, 1000, "2 por ciclo", "15 dias", "7 dias",
         "Iniciar preventivamente quando as condições climáticas forem favoráveis à doença e repetir, se necessário, em intervalos de 15 dias. Máximo de 2 aplicações por ciclo."),
    # Adiconstar
    _ind(5, 5, "Verrugose", "Cladosporium herbarum", "400", "mL/ha", 400, 400, "ha", "800 L/ha", 800, 800, "6", "14 dias", "7 dias",
         "Iniciar preventivamente quando as condições forem favoráveis à doença, a partir do início da frutificação. Máximo de 6 aplicações, com intervalo de 14 dias."),
    # Airone
    _ind(6, 4, "Antracnose", "Colletotrichum gloeosporioides", "1,5 a 4,0", "L/ha", 1.5, 4.0, "ha", "2.000 L/ha (terrestre)", 2000, 2000, "2", "18 a 30 dias", "Sem restrições (cobre inorgânico)", _OBS_AIRONE),
    _ind(6, 5, "Verrugose", "Cladosporium herbarum", "1,5 a 4,0", "L/ha", 1.5, 4.0, "ha", "2.000 L/ha (terrestre)", 2000, 2000, "2", "18 a 30 dias", "Sem restrições (cobre inorgânico)", _OBS_AIRONE),
    # Atak
    _ind(7, 5, "Verrugose", "Cladosporium herbarum", "100", "mL/100L", 100, 100, "100L", "800 a 1.000 L/ha", 800, 1000, "3", "15 dias", "7 dias", _OBS_ATAK),
    _ind(7, 4, "Antracnose", "Colletotrichum gloeosporioides", "100", "mL/100L", 100, 100, "100L", "800 a 1.000 L/ha", 800, 1000, "3", "15 dias", "7 dias", _OBS_ATAK),
    # Orthocide 500
    _ind(8, 4, "Antracnose", "Colletotrichum gloeosporioides", "2,0 a 2,4", "kg/ha", 2.0, 2.4, "ha", "500 a 1.000 L/ha", 500, 1000, "3 por ciclo", "7 dias", "7 dias", _OBS_ORTHO),
    _ind(8, 20, "Crestamento-foliar", "Phytophthora cinnamomi", "2,0 a 2,5", "kg/ha", 2.0, 2.5, "ha", "500 a 1.000 L/ha", 500, 1000, "3 por ciclo", "7 dias", "7 dias", _OBS_ORTHO),
    # Revus
    _ind(9, 16, "Podridão-das-raízes", "Phytophthora cinnamomi", "400 a 600", "mL/ha", 400, 600, "ha", "400 a 800 L/ha", 400, 800, "4 por ano", "7 dias", "1 dia",
         "Iniciar preventivamente quando as condições forem favoráveis à doença. Doses menores sob baixa pressão e maiores sob condições severas. Adicionar espalhante adesivo à calda."),
    # Unix 750 WG
    _ind(10, 1, "Mancha-parda", "Alternaria passiflorae", "250 a 750", "g/ha", 250, 750, "ha", "600 L/ha (terrestre)", 600, 600, "4 por ciclo", "até 14 dias", "7 dias", _OBS_UNIX),
    _ind(10, 19, "Mofo-branco", "Sclerotinia sclerotiorum", "250 a 750", "g/ha", 250, 750, "ha", "600 L/ha (terrestre)", 600, 600, "4 por ciclo", "até 14 dias", "7 dias", _OBS_UNIX),
    _ind(10, 17, "Septoriose", "Septoria passiflorae", "250 a 750", "g/ha", 250, 750, "ha", "600 L/ha (terrestre)", 600, 600, "4 por ciclo", "até 14 dias", "7 dias", _OBS_UNIX),
    # Kasumin
    _ind(11, 18, "Mancha-bacteriana-oleosa ou Bacteriose", "Xanthomonas campestris pv. passiflorae", "300", "mL/100L", 300, 300, "100L", "600 L/ha (terrestre)", 600, 600, "6", "7 dias", "14 dias",
         "Aplicações preventivas, que podem ser repetidas conforme a incidência da doença, com intervalos de 7 dias."),
    # Timorex Gold
    _ind(12, 18, "Mancha Oleosa", "Xanthomonas campestris pv. passiflorae", "1,0 a 1,5", "L/ha", 1.0, 1.5, "ha", "600 a 1.000 L/ha", 600, 1000, "Não informado na bula", "7 a 10 dias", "Não determinado na bula",
         "Iniciar preventivamente em períodos favoráveis ao patógeno. Dose e frequência dependem do histórico da área e das condições ambientais; usar intervalos menores sob chuvas frequentes."),
    # Flutrigran
    _ind(13, 4, "Antracnose", "Colletotrichum gloeosporioides", "166 a 250", "g/kg", 166, 250, None, "0,2 L/planta", None, None, "2 por ciclo", "15 dias", "7 dias", _OBS_FLUT),
    _ind(13, 4, "Antracnose", "Glomerella cingulata", "166 a 250", "g/kg", 166, 250, None, "1.000 a 2.000 L/ha", 1000, 2000, "2 por ciclo", "15 dias", "7 dias", _OBS_FLUT),
    _ind(13, 14, "Mancha-de-cercospora", "Pseudocercospora passiflorae", "166 a 250", "g/kg", 166, 250, None, "500 L/ha", 500, 500, "2 por ciclo", "15 dias", "7 dias", _OBS_FLUT),
    _ind(13, 9, "Oídio", "Oidium caricae", "166 a 250", "g/kg", 166, 250, None, "0,2 L/planta", None, None, "2 por ciclo", "15 dias", "7 dias", _OBS_FLUT),
    _ind(13, 9, "Oídio", "Oidium mangiferae", "166 a 250", "g/kg", 166, 250, None, "1.000 a 2.000 L/ha", 1000, 2000, "2 por ciclo", "15 dias", "7 dias", _OBS_FLUT),
    _ind(13, 9, "Oídio", "Ovulariopsis papayae", "166 a 250", "g/kg", 166, 250, None, "0,2 L/planta", None, None, "2 por ciclo", "15 dias", "7 dias", _OBS_FLUT),
    _ind(13, 21, "Podridão-da-haste-do-mamoeiro", "Lasiodiplodia theobromae", "166 a 250", "g/kg", 166, 250, None, "0,2 L/planta", None, None, "2 por ciclo", "15 dias", "7 dias", _OBS_FLUT),
    _ind(13, 22, "Sarna", "Asperisporium caricae", "166 a 250", "g/kg", 166, 250, None, "0,2 L/planta", None, None, "2 por ciclo", "15 dias", "7 dias", _OBS_FLUT),
    _ind(13, 5, "Verrugose", "Cladosporium cladosporioides", "166 a 250", "g/kg", 166, 250, None, "500 L/ha", 500, 500, "2 por ciclo", "15 dias", "7 dias", _OBS_FLUT),
    # Miravis Maxx
    _ind(14, 1, "Alternariose", "Alternaria alternata", "400 a 800", "mL/ha", 400, 800, "ha", "600 L/ha (terrestre)", 600, 600, "4 por ciclo", "3 até 7 dias", "14 dias",
         "Iniciar preventivamente ou no máximo no aparecimento dos primeiros sintomas. Se necessário, reaplicar em intervalos de 3 até 7 dias. Máximo de 4 aplicações por ciclo."),
]
