import pandas as pd
from io import BytesIO

def db_popt_uf(conn, uf_codigo, ano):
    try:
        cursor = conn.cursor()

        sql = """
            SELECT
                municipios.nome,
                ufs.sigla,
                popt_censo.pop,
                popt_censo.ano
            FROM municipios
            JOIN ufs
                ON municipios.uf_codigo = ufs.codigo_ibge
            JOIN popt_censo
                ON municipios.id = popt_censo.cod_mun
            WHERE municipios.uf_codigo = ? AND popt_censo.ano = ?
        """
        cursor.execute(sql, (uf_codigo, ano))
        resultados = cursor.fetchall()

        colunas = [coluna[0] for coluna in cursor.description]

        df = pd.DataFrame(resultados, columns=colunas)

        output = BytesIO()
        df.to_excel(output, index=False, engine='openpyxl')
        output.seek(0)
        return output
    
    except Exception as e:
        print(f"Erro: {e}.")
        return []