import json

def salvar_alunos(lista_alunos, caminho_arquivo):

    with open(caminho_arquivo, 'w', encoding="utf-8") as arquivo:

    
        json.dump(
            lista_alunos,
            arquivo,
            ensure_ascii=False, 
            indent=4
             )

        
def carregar_alunos(caminho_arquivo):

    try:

        with open(caminho_arquivo, 'r', encoding="utf-8") as arquivo:

            alunos = json.load(arquivo)

        return alunos

    except FileNotFoundError:

        return []

