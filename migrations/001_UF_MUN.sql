BEGIN;

CREATE TABLE ufs (
    codigo_ibge INTEGER PRIMARY KEY,
    sigla TEXT,
    nome TEXT,
    regiao TEXT
);

CREATE TABLE municipios (
    id INTEGER PRIMARY KEY,
    nome TEXT,
    uf_codigo INTEGER,
    FOREIGN KEY (uf_codigo) REFERENCES uf(codigo_ibge)
);

COMMIT;