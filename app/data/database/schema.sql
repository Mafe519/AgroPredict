CREATE TABLE IF NOT EXISTS doencas (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    classe_modelo   TEXT UNIQUE NOT NULL,
    nome_comum      TEXT NOT NULL,
    nome_cientifico TEXT,
    descricao       TEXT,
    sintomas        TEXT,
    impactos        TEXT,
    recomendacoes   TEXT
);

CREATE TABLE IF NOT EXISTS produtos (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    doenca_id           INTEGER NOT NULL REFERENCES doencas(id),
    nome_comercial      TEXT NOT NULL,
    ingrediente_ativo   TEXT,
    grupo_quimico       TEXT,
    dose_valor          TEXT,
    dose_unidade        TEXT,
    vol_calda           TEXT,
    num_aplicacoes      TEXT,
    intervalo_seguranca TEXT,
    observacoes         TEXT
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
