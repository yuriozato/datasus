BEGIN;

CREATE TABLE pops_censo (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cod_mun INTEGER NOT NULL,
    ano TEXT NOT NULL,
    sexo INTEGER,
    idade TEXT,
    pop INTEGER NOT NULL,
    FOREIGN KEY (cod_mun) REFERENCES municipios (id)
);

CREATE TABLE popt_censo (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cod_mun INTEGER NOT NULL,
    ano TEXT NOT NULL,
    pop INTEGER NOT NULL,
    FOREIGN KEY (cod_mun) REFERENCES municipios (id)
);

COMMIT;