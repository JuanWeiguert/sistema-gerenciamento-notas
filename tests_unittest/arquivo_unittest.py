
import json
import tempfile
import unittest
from pathlib import Path

from arquivo import salvar_alunos, carregar_alunos
from aluno import adicionar_aluno


class TestArquivo(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.tmp_path = Path(self.temp_dir.name)

    def test_salvar_alunos_em_arquivo_json(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)
        adicionar_aluno(alunos, "Maria", 5, 6, 6)

        caminho_arquivo = self.tmp_path / "alunos.json"

        salvar_alunos(alunos, caminho_arquivo)

        self.assertTrue(caminho_arquivo.exists())

        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            dados_salvos = json.load(arquivo)

        self.assertEqual(len(dados_salvos), 2)
        self.assertEqual(dados_salvos[0]["nome"], "Juan")
        self.assertEqual(dados_salvos[1]["nome"], "Maria")
        self.assertEqual(dados_salvos[1]["situacao"], "Recuperação")

    def test_salvar_lista_vazia_em_arquivo_json(self):
        alunos = []

        caminho_arquivo = self.tmp_path / "alunos.json"

        salvar_alunos(alunos, caminho_arquivo)

        self.assertTrue(caminho_arquivo.exists())

        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            dados_salvos = json.load(arquivo)

        self.assertEqual(dados_salvos, [])

    def test_salvar_aluno_com_acentos_em_arquivo_json(self):
        alunos = []

        adicionar_aluno(alunos, "José", 5, 6, 7)
        adicionar_aluno(alunos, "Ana", 7, 6, 8)

        caminho_arquivo = self.tmp_path / "alunos.json"

        salvar_alunos(alunos, caminho_arquivo)

        self.assertTrue(caminho_arquivo.exists())

        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            conteudo_bruto = arquivo.read()

        self.assertIn("José", conteudo_bruto)
        self.assertNotIn("Jos\\u00e9", conteudo_bruto)

        dados_salvos = json.loads(conteudo_bruto)

        self.assertEqual(len(dados_salvos), 2)
        self.assertEqual(dados_salvos[0]["nome"], "José")
        self.assertEqual(dados_salvos[1]["nome"], "Ana")
        self.assertEqual(dados_salvos[0]["situacao"], "Recuperação")
        self.assertEqual(dados_salvos[1]["situacao"], "Aprovado")

    def test_carregar_alunos_de_arquivo_json(self):
        alunos = []

        adicionar_aluno(alunos, "Carlos", 7, 5, 6)
        adicionar_aluno(alunos, "Lucia", 9, 8, 10)
        adicionar_aluno(alunos, "Pedro", 3, 4, 2)

        caminho_arquivo = self.tmp_path / "alunos.json"

        salvar_alunos(alunos, caminho_arquivo)

        alunos_carregados = carregar_alunos(caminho_arquivo)

        self.assertEqual(len(alunos_carregados), 3)
        self.assertEqual(alunos_carregados[0]["nome"], "Carlos")
        self.assertEqual(alunos_carregados[1]["nome"], "Lucia")
        self.assertEqual(alunos_carregados[2]["nome"], "Pedro")
        self.assertEqual(alunos_carregados[0]["situacao"], "Recuperação")
        self.assertEqual(alunos_carregados[1]["situacao"], "Aprovado")
        self.assertEqual(alunos_carregados[2]["situacao"], "Reprovado")

    def test_carregar_alunos_de_arquivo_json_inexistente(self):
        caminho_arquivo = self.tmp_path / "alunos_inexistente.json"

        alunos_carregados = carregar_alunos(caminho_arquivo)

        self.assertEqual(alunos_carregados, [])

    def test_carregar_alunos_de_arquivo_json_vazio(self):
        caminho_arquivo = self.tmp_path / "alunos.json"

        with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
            json.dump([], arquivo)

        alunos_carregados = carregar_alunos(caminho_arquivo)

        self.assertEqual(alunos_carregados, [])

    def test_carregar_alunos_com_acentos(self):
        alunos = []

        adicionar_aluno(alunos, "José", 5, 6, 7)
        adicionar_aluno(alunos, "João", 1, 0, 2)
        adicionar_aluno(alunos, "María", 9, 8, 10)

        caminho_arquivo = self.tmp_path / "alunos.json"

        salvar_alunos(alunos, caminho_arquivo)

        alunos_carregados = carregar_alunos(caminho_arquivo)

        self.assertEqual(len(alunos_carregados), 3)
        self.assertEqual(alunos_carregados[0]["nome"], "José")
        self.assertEqual(alunos_carregados[1]["nome"], "João")
        self.assertEqual(alunos_carregados[2]["nome"], "María")
        self.assertEqual(alunos_carregados[0]["situacao"], "Recuperação")
        self.assertEqual(alunos_carregados[1]["situacao"], "Reprovado")
        self.assertEqual(alunos_carregados[2]["situacao"], "Aprovado")
