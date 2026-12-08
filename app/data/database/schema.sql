CREATE TABLE IF NOT EXISTS doencas (
    id                   INTEGER PRIMARY KEY AUTOINCREMENT,
    classe_modelo        TEXT UNIQUE,
    nome_comum           TEXT NOT NULL UNIQUE,
    nome_cientifico      TEXT,
    tipo_agente          TEXT,
    descricao            TEXT,
    sintomas             TEXT,
    impactos             TEXT,
    recomendacoes        TEXT,
    condicoes_favoraveis TEXT,
    controle_cultural    TEXT,
    controle_quimico     TEXT,
    controle_biologico   TEXT,
    observacoes          TEXT,
    fonte                TEXT
);

CREATE TABLE IF NOT EXISTS produtos (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_comercial    TEXT NOT NULL UNIQUE,
    registro_mapa     TEXT NOT NULL UNIQUE,
    titular           TEXT,
    ingrediente_ativo TEXT,
    grupo_quimico     TEXT,
    classe            TEXT,
    formulacao        TEXT,
    bula_versao       TEXT,
    fonte_url         TEXT,
    restricoes        TEXT
);

CREATE TABLE IF NOT EXISTS indicacoes (
    id                   INTEGER PRIMARY KEY AUTOINCREMENT,
    produto_id           INTEGER NOT NULL REFERENCES produtos(id),
    doenca_id            INTEGER NOT NULL REFERENCES doencas(id),
    alvo_nome_comum      TEXT NOT NULL,
    alvo_cientifico      TEXT NOT NULL,
    dose_valor           TEXT NOT NULL,
    dose_unidade         TEXT NOT NULL,
    dose_min             REAL,
    dose_max             REAL,
    dose_base            TEXT CHECK (dose_base IN ('ha', '100L')),
    vol_calda            TEXT,
    calda_min            REAL,
    calda_max            REAL,
    num_aplicacoes       TEXT,
    intervalo_aplicacoes TEXT,
    intervalo_seguranca  TEXT,
    observacoes          TEXT,
    UNIQUE (produto_id, doenca_id, alvo_cientifico)
);

CREATE TABLE IF NOT EXISTS receituarios (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    doenca_id      INTEGER REFERENCES doencas(id),
    produto_id     INTEGER REFERENCES produtos(id),
    area_ha        REAL NOT NULL,
    data_emissao   TEXT NOT NULL,
    caminho_pdf    TEXT,
    imagem_path    TEXT,
    confianca      REAL
);

CREATE INDEX IF NOT EXISTS idx_indicacoes_doenca ON indicacoes(doenca_id);
CREATE INDEX IF NOT EXISTS idx_indicacoes_produto ON indicacoes(produto_id);
