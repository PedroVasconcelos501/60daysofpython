import json 
from typing import Any
 
def salvar_dados(arquivo: str, dados: Any) -> None:
    
    """
    Função que salva os dados em um arquivo JSON.
 
    :param: arquivo: Nome do arquivo onde os dados serão salvos.
    :param: dados: Dados a serem salvos no arquivo JSON
    """
    with open(arquivo, 'w', encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False);
        
        
def carregar_dados (arquivo: str) -> Any:
    """
    Le os dados do arquivo JSON
    
    :param arquivo: caminho do arquivo JSON
    :return: Dados carregador e lidos do arquivo JSON
    """
    try:
        with open(arquivo, 'r', encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Arquivo {arquivo} não encontrado.")
        return {}
    
dados_exemplo = {"nome": "João", "idade": 30, "cidade": "São Paulo"};

nome_arquivo = "dados.json"

salvar_dados(nome_arquivo, dados_exemplo)

dados_carregados = carregar_dados(nome_arquivo)

print(dados_carregados)