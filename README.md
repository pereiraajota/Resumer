Assistente de Resumos de Vídeos do YouTube

Um assistente de linha de comando (CLI) desenvolvido em Python que automatiza o processo de extração de legendas de vídeos do YouTube e utiliza a API do Gemini para gerar resumos estruturados e inteligentes.

Funcionalidades:
    Extração Automática: Identifica ID do vídeo a parti de URLs padrão.
        Shorts, Mobile ou Navegador.
    Suporte a Idiomas: Baixa legendas inglês e português diretamente da API do YouTube.
    Resumos com IA: Integração com o modelo atual da Gemini para criar resumos claros e     consisos.
    Interface: Utiliza a biblioteca 'rich' para exibir mensagens no terminal.

Tecnologias Utilizadas:
    Python 3.10+.
    Google GenAI SDK.
    Rich.
    Python DotEnv.

Pré-Requisitos:
    Para começar você precisará:
        Ter o Python instalado no seu computador.
        Obter uma chave de API do Gemini através do Google IA Studio
        