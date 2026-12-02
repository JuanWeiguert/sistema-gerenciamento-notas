import json

from arquivo import salvar_alunos, carregar_alunos

from aluno import adicionar_aluno


def test_salvar_alunos_em_arquivo_json(tmp_path):
    
    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)
    adicionar_aluno(alunos, "Maria", 5, 6, 6)

    # Define o caminho do arquivo temporário
    caminho_arquivo = tmp_path / "alunos.json"

    # Salva os alunos no arquivo JSON
    salvar_alunos(alunos, caminho_arquivo)

    # Verifica se o arquivo foi criado
    assert caminho_arquivo.exists()

    # Lê o conteúdo do arquivo e verifica se os dados estão corretos
    with open(caminho_arquivo, 'r', encoding="utf-8") as arquivo:
        dados_salvos = json.load(arquivo)

    assert len(dados_salvos) == 2
    assert dados_salvos[0]["nome"] == "Juan"    
    assert dados_salvos[1]["nome"] == "Maria"
    assert dados_salvos[1]["situacao"] == "Recuperação"

def test_salvar_lista_vazia_em_arquivo_json(tmp_path):

    alunos = []

    caminho_arquivo = tmp_path / "alunos.json"

    salvar_alunos(alunos, caminho_arquivo)

    assert caminho_arquivo.exists()

    with open(caminho_arquivo, 'r', encoding="utf-8") as arquivo:
        dados_salvos = json.load(arquivo)

    assert dados_salvos == []

def test_salvar_aluno_com_acentos_em_arquivo_json(tmp_path):

    alunos = []

    adicionar_aluno(alunos, "José", 5, 6, 7)
    adicionar_aluno(alunos, "Ana", 7, 6, 8)

    caminho_arquivo = tmp_path / "alunos.json"

    salvar_alunos(alunos, caminho_arquivo)

    assert caminho_arquivo.exists()

    with open(caminho_arquivo, 'r', encoding="utf-8") as arquivo:
        conteudo_bruto = arquivo.read()

    assert "José" in conteudo_bruto
    assert "Jos\\u00e9" not in conteudo_bruto

    dados_salvos = json.loads(conteudo_bruto)

    assert len(dados_salvos) == 2
    assert dados_salvos[0]["nome"] == "José"
    assert dados_salvos[1]["nome"] == "Ana"
    assert dados_salvos[0]["situacao"] == "Recuperação"
    assert dados_salvos[1]["situacao"] == "Aprovado"


def test_carregar_alunos_de_arquivo_json(tmp_path):
    alunos = []

    adicionar_aluno(alunos, "Carlos", 7, 5, 6)
    adicionar_aluno(alunos, "Lucia", 9, 8, 10)
    adicionar_aluno(alunos, "Pedro", 3, 4, 2)

    caminho_arquivo = tmp_path / "alunos.json"

    salvar_alunos(alunos, caminho_arquivo)

    # Carrega os alunos do arquivo JSON
    alunos_carregados = carregar_alunos(caminho_arquivo)

    assert len(alunos_carregados) == 3
    assert alunos_carregados[0]["nome"] == "Carlos"
    assert alunos_carregados[1]["nome"] == "Lucia"
    assert alunos_carregados[2]["nome"] == "Pedro"
    assert alunos_carregados[0]["situacao"] == "Recuperação"
    assert alunos_carregados[1]["situacao"] == "Aprovado"
    assert alunos_carregados[2]["situacao"] == "Reprovado"

def test_carregar_alunos_de_arquivo_json_inexistente(tmp_path):
    caminho_arquivo = tmp_path / "alunos_inexistente.json"

    alunos_carregados = carregar_alunos(caminho_arquivo)

    assert alunos_carregados == []

def test_carregar_alunos_de_arquivo_json_vazio(tmp_path):
    caminho_arquivo = tmp_path / "alunos.json"

    with open(caminho_arquivo, 'w', encoding="utf-8") as arquivo:
        json.dump([], arquivo)

    alunos_carregados = carregar_alunos(caminho_arquivo)

    assert alunos_carregados == []

def test_carregar_alunos_com_acentos(tmp_path):
    alunos = []

    adicionar_aluno(alunos, "José", 5, 6, 7)
    adicionar_aluno(alunos, "João", 1, 0, 2)
    adicionar_aluno(alunos, "María", 9, 8, 10)

    caminho_arquivo = tmp_path / "alunos.json"

    salvar_alunos(alunos, caminho_arquivo)

    alunos_carregados = carregar_alunos(caminho_arquivo)

    assert len(alunos_carregados) == 3
    assert alunos_carregados[0]["nome"] == "José"
    assert alunos_carregados[1]["nome"] == "João"
    assert alunos_carregados[2]["nome"] == "María"
    assert alunos_carregados[0]["situacao"] == "Recuperação"
    assert alunos_carregados[1]["situacao"] == "Reprovado"
    assert alunos_carregados[2]["situacao"] == "Aprovado"