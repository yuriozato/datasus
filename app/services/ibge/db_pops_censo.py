import sqlite3
import os

conn = sqlite3.connect('data/datasus.db')
cursor = conn.cursor()
ARQUIVO = 'IBGE/CENSO/POPS25.txt'

with open(ARQUIVO, 'r', encoding='utf-8') as arquivo:
    for linha in arquivo:
        itens = linha.strip().split()

        if len(itens) >= 3:
            codigo_mun = int(itens[1])
            ano = itens[2]
            sexo = int(itens[3])
            idade = itens[4]
            pop = int(itens[5])

            cursor.execute('''
                INSERT OR IGNORE INTO pops_censo (cod_mun, ano, sexo, idade, pop)
                VALUES (?, ?, ?, ?, ?)
            ''', (codigo_mun, ano, sexo, idade, pop))
conn.commit()
conn.close()

print("Dados importados com sucesso!")