from app.utilitarios.dicionarios import SEXOS

def validar(valor, *validacoes):
    for validacao in validacoes:
        valor = validacao(valor)
    return valor

def validar_campo_obrigatorio(campo, nome_campo='Campo'):
    if not campo:
        return f'{nome_campo} é obrigatório.'
    
    return None

def validar_sexo(sexo, nome_campo='Campo'):
    if sexo not in SEXOS:
        return f'{nome_campo} é obrigatório.'
    
    return None