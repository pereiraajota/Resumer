import re

def get_id(link: str) -> str | None:

    # cria a expressão que desejamos procurar dentro da string por re
    #               -         parte 1                       - -        parte 2             -
    standard = r'(?:v=|\/shorts\/|\/embed\/|\/v\/|youtu\.be\/|\/watch\?v=)([a-zA-Z0-9_-]{11})'
    # na parte 1: faz identificar onde começar a procurar
    # na parte 2: o universo do que pode achar e quantos caracteres serão
    # o 'r' é a string crua, ignorando comandos Python como '/n' e afins

    # buscar a expressão dentro do link
    match = re.search(standard, link)

    if match:
        # retorna tudo que eu achei no primeiro parênteses
        return match.group(1)
    # se não achar o padrão retorna None
    return None