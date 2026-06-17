from src.views import get_link, show_summary, show_error
from src.service import get_transcription
from src.api import generate_summary
from rich.console import Console

console = Console()

def main():

    link = get_link()

    if not link:
        show_error('Nenhum link encontrado.')
        return
    
    with console.status("[bold green]Baixando legenda do YouTube...[/bold green]"):
        sucess, content = get_transcription(link)

    if not sucess:
        show_error(content)
        return

    with console.status("[bold magenta]IA gerando o resumo... (isso pode levar alguns segundos)[/bold magenta]"):
        summary = generate_summary(content)

    show_summary(summary)

if __name__ == '__main__':
    main()
