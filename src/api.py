import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Configurando a API com a chave que o sistema pegou de .env por meio de OS
#                       os.getenv(<chave>)
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def generate_summary(text: str):
    
    try:
        # instanciar o modelo que o Gemini vai usar
        model = genai.GenerativeModel('gemini-1.5-flash')

        # criar o prompt para mandar a IA
        prompt = 'Faça um resumo - em português - de forma estruturada,\n' \
                'Com linguagem acadêmica. E em texto corrido - sem divisão em tópicos.\n' \
                f'Do seguinte texto: {text}'

        # envia o prompt e espera a resposta
        response = model.generate_content(prompt)

        # retorna apenas o texto da resposta da IA
        return response.text
    
    # Capta o que deu errado e retorna o erro
    except Exception as e:
        return f'Erro de conexão com a IA: {e}.'
    