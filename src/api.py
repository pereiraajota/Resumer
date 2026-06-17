import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

def generate_summary(text: str):
    
    try:

        # criar o prompt para mandar a IA
        prompt = 'Faça um resumo - em português - de forma estruturada,\n' \
                'Com linguagem acadêmica. E em texto corrido - sem divisão em tópicos.\n' \
                f'Do seguinte texto: {text}'

        # envia o prompt e espera a resposta
        response = client.models.generate_content(
            model="gemini-1.5-flash",
            contents=prompt,
        )

        # retorna apenas o texto da resposta da IA
        return response.text
    
    # Capta o que deu errado e retorna o erro
    except Exception as e:
        return f'Erro de conexão com a IA: {e}.'
    