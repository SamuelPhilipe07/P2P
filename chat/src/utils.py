# Arquivo: src/utils.py
import json
import os
import sys

def load_config(filename='config.json'):
    """
    Carrega as configurações do arquivo JSON.
    Encerra o programa se o arquivo não existir ou for inválido.
    """
    # Garante que o caminho é relativo à raiz do projeto
    base_path = os.getcwd() 
    file_path = os.path.join(base_path, filename)

    if not os.path.exists(file_path):
        print(f"[!] Erro Crítico: Arquivo de configuração '{filename}' não encontrado.")
        print(f"    Esperado em: {file_path}")
        sys.exit(1)

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
            return config
    except json.JSONDecodeError as e:
        print(f"[!] Erro Crítico: O arquivo '{filename}' contém JSON inválido.")
        print(f"    Detalhe: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"[!] Erro desconhecido ao ler config: {e}")
        sys.exit(1)