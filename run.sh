#!/bin/zsh

# Garante que o script vai rodar a partir da pasta onde ele está salvo
cd "$(dirname "$0")"

echo "🚀 Iniciando o Assistente de Resumos..."

# 1. Ativa o ambiente virtual do seu projeto
source .venv/bin/activate

# 2. Executa o programa principal
python3 main.py

# 3. Desativa o ambiente virtual ao fechar o programa
deactivate
