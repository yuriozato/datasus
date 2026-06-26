import pandas as pd
from io import BytesIO

def db_pops_filtros(conn, filtros):

    try:
        cursor = conn.cursor()

        query = """
            SELECT
                municipios.nome,
                ufs.sigla,
                pops_censo.ano,
                pops_censo.sexo,
                pops_censo.idade,
                pops_censo.pop
            FROM municipios
            JOIN ufs
                ON municipios.uf_codigo = ufs.codigo_ibge
            JOIN pops_censo
                ON municipios.id = pops_censo.cod_mun
            WHERE 1=1
        """

        params = []

        if filtros.get('ano'):
            query += " AND pops_censo.ano = ?"
            params.append(filtros['ano'])

        if filtros.get('uf_codigo'):
            query += " AND municipios.uf_codigo = ?"
            params.append(filtros['uf_codigo'])

        if filtros.get('sexo'):
            query += " AND pops_censo.sexo = ?"
            params.append(filtros['sexo'])
        
        if filtros.get('idade_inicial'):
            query += " AND pops_censo.idade >= ?"
            params.append(filtros['idade_inicial'])
        
        if filtros.get('idade_final'):
            query += " AND pops_censo.idade <= ?"
            params.append(filtros['idade_final'])

        cursor.execute(query, params)
        resultado = cursor.fetchall()
        
        colunas = [coluna[0] for coluna in cursor.description]

        df = pd.DataFrame(resultado, columns = colunas)

        output = BytesIO()
        df.to_excel(output, index=False, engine='openpyxl')
        output.seek(0)
        return output
    
    except Exception as e:
        print(f"Erro: {e}.")
        return []