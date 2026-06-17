import re
from youtube_transcript_api import YouTubeTranscriptApi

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

def get_transcription(link: str) -> str | None:

    # tenta obter o link por meio da função 'get_id'
    id_video = get_id(link)

    # se a função não conseguir extrair o id do vídeo, já acusa aqui
    if not id_video:
        return False, f'Link inválido.'
    
    try:
        # busca a legenda por meio da API mandando o id do vídeo e as linguagens que podem estar
        ytt_api = YouTubeTranscriptApi()
        fetched = ytt_api.fetch(id_video, languages=['pt', 'en'])
        #                                   se quiser outras linguagens, adicionar aqui ˆ

        # com base no retorno da API (que é por meio de dicionários), precisamos unir apenas o campo texto deles
        full_legend = ' '.join([bloco.text for bloco in fetched])

        # verifica se a legenda completa está vazia, e se estiver, retorna inválido
        if not full_legend.strip():
            return False, f'Transcrição inválida.'
        
        # retorna a legenda completa
        return True, full_legend
    
    # caso algo dê muito errado
    except Exception as e:
        return False, f'Erro ao obter a legenda: {e}.'
