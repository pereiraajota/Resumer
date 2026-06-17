from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel

# Instanciamos o objeto Console que controla a mágica das cores e caixas
console = Console()

def solicitar_link_usuario() -> str:
    # O console.input aceita cores. [bold purple] deixa o texto em negrito e roxo.
    console.print("\n[bold purple]🤖 ASSISTENTE DE RESUMOS DE VÍDEO[/bold purple]", justify="center")
    console.print("[dim]Insira um link do YouTube para gerar o resumo através de IA[/dim]\n", justify="center")
    
    link = console.input("[bold cyan]🔗 Cole a URL do vídeo aqui: [/bold cyan]")
    return link.strip()

def exibir_resumo_formatado(texto_resumo: str):
    # Convertemos o texto bruto do Gemini em um objeto Markdown do Rich
    conteudo_markdown = Markdown(texto_resumo)
    
    # Criamos um Painel (uma caixa estilizada) para colocar o resumo dentro
    painel = Panel(
        conteudo_markdown, 
        title="[bold green]📋 Resumo da IA[/bold green]", 
        border_style="purple",
        expand=False
    )
    
    console.print("\n")
    console.print(painel)
    console.print("\n")

def exibir_mensagem_erro(mensagem: str):
    # Uma função utilitária para exibir erros de forma destacada em vermelho
    console.print(f"\n[bold red]❌ {mensagem}[/bold red]\n")