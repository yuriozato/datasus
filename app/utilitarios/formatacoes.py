import unicodedata

def remover_acentos(texto):
    nfkd_form = unicodedata.normalize('NFKD', texto)
    texto_sem_acento = nfkd_form.encode('ASCII', 'ignore').decode('ASCII')
    return texto_sem_acento