import sqlite3
import os
from app.utilitarios.formatacoes import remover_acentos

conn = sqlite3.connect('data/datasus.db')
cursor = conn.cursor()
ARQUIVO = 'app/database/auxiliar.txt'

with open(ARQUIVO, 'r', encoding='utf-8') as arquivo:
    for linha in arquivo:
        itens = linha.strip().split()

        if len(itens) >= 3:
            id_municipio = int(itens[1])
            uf_codigo = int(str(id_municipio)[:2])
            nome_municipio = remover_acentos(" ".join(itens[2:-1]).upper())

            cursor.execute('''
                INSERT OR IGNORE INTO municipios (id, nome, uf_codigo)
                VALUES (?, ?, ?)
            ''', (id_municipio, nome_municipio, uf_codigo))
conn.commit()
conn.close()

print("Dados importados com sucesso!")