from src.views import get_link, show_summary, show_error
from src.service import get_transciption
from src.api import generate_summary
from rich.console import Console

def main():

    link = get_link()

    if not link:
        show_error('Nenhum link encontrado.')
        return
    
    with Console.status("[bold green]Baixando legenda do YouTube...[/bold green]"):
        sucess, content = get_transciption(link)

    if not sucess:
        show_error(content)
        return

    with Console.status("[bold magenta]IA gerando o resumo... (isso pode levar alguns segundos)[/bold magenta]"):
        summary = generate_summary(content)

    show_summary(summary)

if __name__ == '__main__':
    main()
