import sqlite3
import os

conn = sqlite3.connect('data/datasus.db')
cursor = conn.cursor()
ARQUIVO = 'IBGE/CENSO/POPTBR25.txt'

with open(ARQUIVO, 'r', encoding='utf-8') as arquivo:
    for linha in arquivo:
        itens = linha.strip().split()

        if len(itens) >= 3:
            codigo_mun = int(itens[1])
            ano = itens[2]
            pop = int(itens[3])

            cursor.execute('''
                INSERT OR IGNORE INTO popt_censo (cod_mun, ano, pop)
                VALUES (?, ?, ?)
            ''', (codigo_mun, ano, pop))
conn.commit()
conn.close()

print("Dados importados com sucesso!")