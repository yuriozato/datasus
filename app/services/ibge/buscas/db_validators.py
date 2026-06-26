def db_buscar_uf_codigo(conn, codigo):
    cursor = conn.cursor()

    try:
        query = 'SELECT 1 FROM ufs WHERE codigo_ibge = ?'
        cursor.execute(query, (codigo,))
        resultado = cursor.fetchone()
        return resultado is not None
    
    except Exception as e:
        print(e)
        return None
    
    finally:
        cursor.close()