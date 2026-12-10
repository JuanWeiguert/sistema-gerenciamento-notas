
import math
import unittest

from aluno import calcular_media, validar_nota, validar_nome, verificar_situacao, gerar_boletim, adicionar_aluno, buscar_aluno, remover_aluno, atualizar_notas, calcular_media_geral_da_turma, contar_situacoes_da_turma, melhores_alunos_da_turma, ordenar_alunos_por_media, buscar_aluno_por_media


class TestCalcularMedia(unittest.TestCase):

    def test_calcular_media(self):
        resultado = calcular_media(8, 7, 9)

        self.assertEqual(resultado, 8)

    def test_calcular_media_vazias(self):
        with self.assertRaises(ValueError):
            calcular_media(None, None, None)

    def test_calcular_media_none(self):
        casos = [
            (None, 7, 9),
            (8, None, 9),
            (8, 7, None)
        ]

        for notas in casos:
            with self.subTest(notas=notas):
                with self.assertRaisesRegex(
                    ValueError,
                    "Nenhuma das notas pode ser None"
                ):
                    calcular_media(*notas)

    def test_calcular_primeira_media_negativa(self):
        with self.assertRaises(ValueError):
            calcular_media(-1, 7, 9)

    def test_calcular_segunda_media_negativa(self):
        with self.assertRaises(ValueError):
            calcular_media(1, -7, 9)

    def test_calcular_terceira_media_negativa(self):
        with self.assertRaises(ValueError):
            calcular_media(1, 7, -9)

    def test_calcular_primeira_da_media_maior_que_dez(self):
        with self.assertRaises(ValueError):
            calcular_media(11, 7, 9)

    def test_calcular_segunda_da_media_maior_que_dez(self):
        with self.assertRaises(ValueError):
            calcular_media(7, 11, 9)

    def test_calcular_terceira_da_media_maior_que_dez(self):
        with self.assertRaises(ValueError):
            calcular_media(7, 9, 11)

    def test_calcular_media_decimal(self):
        resultado = calcular_media(8.5, 7.2, 9.1)
        esperado = (8.5 + 7.2 + 9.1) / 3

        self.assertTrue(math.isclose(
            resultado,
            esperado,
            rel_tol=1e-9
        ))

    def test_calcular_media_texto(self):
        with self.assertRaises(ValueError):
            calcular_media("oito", 7, 9)

    def test_calcular_media_notas_zero(self):
        resultado = calcular_media(0, 0, 0)

        self.assertEqual(resultado, 0)

    def test_calcular_media_notas_dez(self):
        resultado = calcular_media(10, 10, 10)

        self.assertEqual(resultado, 10)

    def test_calcular_segunda_media_negativa_proxima_de_zero(self):
        with self.assertRaises(ValueError):
            calcular_media(8, -0.5, 9)

    def test_calcular_terceira_media_negativa_proxima_de_zero(self):
        with self.assertRaises(ValueError):
            calcular_media(8, 7, -0.5)

   
class TestValidarNota(unittest.TestCase):

    def test_validar_nota_none(self):
        with self.assertRaises(ValueError):
            validar_nota(None)

    def test_validar_nota_zero(self):
        validar_nota(0)

    def test_validar_nota_dez(self):
        validar_nota(10)

    def test_validar_nota_texto(self):
        with self.assertRaises(ValueError):
            validar_nota("sete")

    def test_validar_nota_decimal_valida(self):
        validar_nota(8.5)

    def test_validar_nota_decimal(self):
        with self.assertRaises(ValueError):
            validar_nota(11.5)

    def test_validar_nota_negativa(self):
        with self.assertRaises(ValueError):
            validar_nota(-1)

    def test_validar_nota_string_vazia(self):
        with self.assertRaisesRegex(
            ValueError,
            "A nota não pode ficar vazia"
        ):
            validar_nota("")

    def test_validar_nota_string_com_espacos(self):
        with self.assertRaisesRegex(
            ValueError,
            "A nota não pode ficar vazia"
        ):
            validar_nota("   ")

    def test_validar_nota_com_uma_casa_decimal(self):
        validar_nota(7.5)

    def test_validar_nota_com_duas_casas_decimais(self):
        with self.assertRaises(ValueError):
            validar_nota(7.55)

    def test_validar_nota_tipo_invalido(self):
        with self.assertRaisesRegex(
            ValueError,
            "A nota deve ser um número"
        ):
            validar_nota([])

    def test_validar_nota_maior_que_dez_proxima_do_limite(self):
        with self.assertRaises(ValueError):
            validar_nota(10.5)


class TestValidarNome(unittest.TestCase):

    def test_validar_nome_valido(self):
        validar_nome("Juan")

    def test_validar_nome_apenas_numeros(self):
        with self.assertRaises(ValueError):
            validar_nome("1")

    def test_validar_nome_vazio(self):
        with self.assertRaises(ValueError):
            validar_nome("")

    def test_validar_nome_espacos(self):
        with self.assertRaises(ValueError):
            validar_nome("   ")

    def test_validar_nome_string(self):
        with self.assertRaises(ValueError):
            validar_nome(123)

    def test_validar_nome_tamanho_maximo(self):
        with self.assertRaises(ValueError):
            validar_nome("a" * 51)

    def test_validar_nome_limite_exato(self):
        validar_nome("a" * 50)


class TestVerificarSituacao(unittest.TestCase):

    def test_aluno_aprovado(self):
        resultado = verificar_situacao(8, 7, 9)

        self.assertEqual(resultado, "Aprovado")

    def test_aluno_reprovado(self):
        resultado = verificar_situacao(4, 5, 3)

        self.assertEqual(resultado, "Reprovado")

    def test_aluno_media_abaixo_de_cinco_proximo_do_limite(self):
        resultado = verificar_situacao(4.9, 4.8, 4.7)

        self.assertEqual(resultado, "Reprovado")

    def test_aluno_com_media_sete(self):
        resultado = verificar_situacao(7, 7, 7)

        self.assertEqual(resultado, "Aprovado")

    def test_aluno_em_recuperacao(self):
        resultado = verificar_situacao(5, 6, 6)

        self.assertEqual(resultado, "Recuperação")

    def test_aluno_com_media_cinco(self):
        resultado = verificar_situacao(5, 5, 5)

        self.assertEqual(resultado, "Recuperação")

    def test_nota_maior_que_dez_dar_erro(self):
        with self.assertRaises(ValueError):
            verificar_situacao(11, 8, 9)

    def test_nota_negativa_dar_erro(self):
        with self.assertRaises(ValueError):
            verificar_situacao(-1, 8, 9)

    def test_segunda_nota_maior_que_dez_dar_erro(self):
        with self.assertRaises(ValueError):
            verificar_situacao(8, 11, 9)

    def test_segunda_nota_negativa_dar_erro(self):
        with self.assertRaises(ValueError):
            verificar_situacao(8, -1, 9)

    def test_terceira_nota_maior_que_dez_dar_erro(self):
        with self.assertRaises(ValueError):
            verificar_situacao(8, 7, 11)

    def test_terceira_nota_negativa_dar_erro(self):
        with self.assertRaises(ValueError):
            verificar_situacao(8, 7, -1)


class TestGerarBoletim(unittest.TestCase):

    def test_gerar_boletim_aluno_aprovado(self):
        boletim = gerar_boletim("Juan", 8, 7, 9)

        self.assertEqual(boletim["nome"], "Juan")
        self.assertEqual(boletim["media"], 8)
        self.assertEqual(boletim["situacao"], "Aprovado")

    def test_gerar_boletim_aluno_reprovado(self):
        boletim = gerar_boletim("Carlos", 4, 5, 3)

        self.assertEqual(boletim["nome"], "Carlos")
        self.assertEqual(boletim["media"], 4)
        self.assertEqual(boletim["situacao"], "Reprovado")

    def test_gerar_boletim_com_notas(self):
        boletim = gerar_boletim("Maria", 5, 6, 6)

        self.assertEqual(boletim["nome"], "Maria")
        self.assertEqual(boletim["nota1"], 5)
        self.assertEqual(boletim["nota2"], 6)
        self.assertEqual(boletim["nota3"], 6)
        self.assertEqual(boletim["media"], 17 / 3)
        self.assertEqual(boletim["situacao"], "Recuperação")

    def test_gerar_boletim_nome_vazio_deve_dar_erro(self):
        with self.assertRaises(ValueError):
            gerar_boletim("  ", 8, 7, 9)

    def test_gerar_boletim_nome_maior_que_50_caracteres_deve_dar_erro(self):
        with self.assertRaises(ValueError):
            gerar_boletim("a" * 51, 8, 7, 9)

    def test_gerar_boletim_nota_invalida(self):
        with self.assertRaises(ValueError):
            gerar_boletim("Juan", 11, 7, 9)


class TestAdicionarAluno(unittest.TestCase):

    def test_adicionar_aluno_na_lista(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        self.assertEqual(len(alunos), 1)
        self.assertEqual(alunos[0]["nome"], "Juan")
        self.assertEqual(alunos[0]["media"], 8)
        self.assertEqual(alunos[0]["situacao"], "Aprovado")

    def test_adicionar_aluno_lista_com_alunos_existentes(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)
        adicionar_aluno(alunos, "Maria", 5, 6, 6)

        self.assertEqual(len(alunos), 2)
        self.assertEqual(alunos[0]["nome"], "Juan")
        self.assertEqual(alunos[1]["nome"], "Maria")

    def test_adicionar_aluno_nota_invalida(self):
        alunos = []

        with self.assertRaises(ValueError):
            adicionar_aluno(alunos, "Juan", 11, 7, 9)

        self.assertEqual(len(alunos), 0)

    def test_adicionar_aluno_nome_igual(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        with self.assertRaises(ValueError):
            adicionar_aluno(alunos, "Juan", 4, 5, 3)

        self.assertEqual(len(alunos), 1)
        self.assertEqual(alunos[0]["nome"], "Juan")

    def test_adicionar_aluno_nome_igual_maiusculas_minusculas(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        with self.assertRaises(ValueError):
            adicionar_aluno(alunos, "JUAN", 4, 5, 3)

        self.assertEqual(len(alunos), 1)
        self.assertEqual(alunos[0]["nome"], "Juan")

    def test_adicionar_aluno_retorna_lista_atualizada(self):
        alunos = []

        resultado = adicionar_aluno(alunos, "Juan", 8, 7, 9)

        self.assertIs(resultado, alunos)
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0]["nome"], "Juan")


class TestBuscarAluno(unittest.TestCase):

    def test_buscar_aluno_pelo_nome(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)
        adicionar_aluno(alunos, "Maria", 5, 6, 6)

        aluno_encontrado = buscar_aluno(alunos, "Maria")

        self.assertEqual(aluno_encontrado["nome"], "Maria")
        self.assertEqual(aluno_encontrado["media"], 17 / 3)
        self.assertEqual(aluno_encontrado["situacao"], "Recuperação")

    def test_buscar_aluno_inexistente(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        aluno = buscar_aluno(alunos, "Carlos")

        self.assertIsNone(aluno)

    def test_buscar_aluno_com_apenas_espacos_deve_dar_erro(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        with self.assertRaises(ValueError):
            buscar_aluno(alunos, "  ")

    def test_buscar_aluno_ignora_maiusculas_minusculas(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)
        aluno_encontrado = buscar_aluno(alunos, "jUaN")

        self.assertIsNotNone(aluno_encontrado)
        self.assertEqual(aluno_encontrado["nome"], "Juan")

    def test_buscar_aluno_ignora_acentos(self):
        alunos = []

        adicionar_aluno(alunos, "João Pedro", 5, 6, 6)

        aluno_encontrado = buscar_aluno(alunos, "Joao Pedro")

        self.assertIsNotNone(aluno_encontrado)
        self.assertEqual(aluno_encontrado["nome"], "João Pedro")

    def test_buscar_aluno_com_diferencas_de_maiusculas_e_acentos(self):
        alunos = []

        adicionar_aluno(alunos, "José Antônio", 5, 6, 6)

        aluno_encontrado = buscar_aluno(alunos, "JOSE ANTONIO")

        self.assertIsNotNone(aluno_encontrado)
        self.assertEqual(aluno_encontrado["nome"], "José Antônio")

    def test_buscar_aluno_com_acentos_e_espacos(self):
        alunos = []

        adicionar_aluno(alunos, "José Antônio", 5, 6, 6)

        aluno_encontrado = buscar_aluno(alunos, "  jose antonio  ")

        self.assertIsNotNone(aluno_encontrado)
        self.assertEqual(aluno_encontrado["nome"], "José Antônio")


class TestRemoverAluno(unittest.TestCase):

    def test_remover_aluno_da_lista(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)
        adicionar_aluno(alunos, "Maria", 5, 6, 6)

        aluno_removido = remover_aluno(alunos, "Maria")

        self.assertEqual(aluno_removido["nome"], "Maria")
        self.assertEqual(aluno_removido["media"], 17 / 3)

        self.assertEqual(len(alunos), 1)
        self.assertEqual(alunos[0]["nome"], "Juan")

    def test_remover_aluno_inexistente(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        with self.assertRaises(ValueError):
            remover_aluno(alunos, "Carlos")

        self.assertEqual(len(alunos), 1)

    def test_remover_aluno_inexistente2(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        with self.assertRaises(ValueError):
            remover_aluno(alunos, "d")

        self.assertEqual(len(alunos), 1)

    def test_remover_unico_aluno(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        remover_aluno(alunos, "Juan")

        self.assertEqual(len(alunos), 0)


class TestAtualizarNotas(unittest.TestCase):

    def test_atualizar_notas_do_aluno(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        aluno = atualizar_notas(alunos, "Juan", 4, 6, 9)

        self.assertEqual(aluno["nome"], "Juan")
        self.assertEqual(aluno["nota1"], 4)
        self.assertEqual(aluno["nota2"], 6)
        self.assertEqual(aluno["nota3"], 9)
        self.assertEqual(aluno["media"], 19 / 3)
        self.assertEqual(aluno["situacao"], "Recuperação")
        self.assertIs(buscar_aluno(alunos, "Juan"), aluno)

    def test_atualizar_notas_aluno_inexistente(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        resultado = atualizar_notas(alunos, "Carlos", 4, 6, 9)

        self.assertIsNone(resultado)

    def test_atualizar_notas_maior_que_10_deve_dar_erro(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        with self.assertRaises(ValueError):
            atualizar_notas(alunos, "Juan", 12, 6, 9)

    def test_atualizar_notas_com_nota_negativa_deve_dar_erro(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        with self.assertRaises(ValueError):
            atualizar_notas(alunos, "Juan", -1, 6, 9)

    def test_atualizar_notas_com_nome_vazio_deve_dar_erro(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        with self.assertRaises(ValueError):
            atualizar_notas(alunos, "  ", 4, 6, 9)

    def test_atualizar_notas_invalidas_nao_altera_aluno(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        with self.assertRaises(ValueError):
            atualizar_notas(alunos, "Juan", 12, 6, 9)

        aluno = buscar_aluno(alunos, "Juan")

        self.assertEqual(aluno["nota1"], 8)
        self.assertEqual(aluno["nota2"], 7)
        self.assertEqual(aluno["nota3"], 9)
        self.assertEqual(aluno["media"], 8)
        self.assertEqual(aluno["situacao"], "Aprovado")


class TestCalcularMediaGeralDaTurma(unittest.TestCase):

    def test_calcular_media_geral_da_turma(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)
        adicionar_aluno(alunos, "Maria", 5, 6, 6)
        adicionar_aluno(alunos, "Carlos", 4, 5, 3)

        media = calcular_media_geral_da_turma(alunos)

        self.assertEqual(media, (8 + (17 / 3) + (12 / 3)) / 3)

    def test_calcular_media_geral_turma_vazia(self):
        alunos = []

        media = calcular_media_geral_da_turma(alunos)

        self.assertEqual(media, 0)

    def test_calcular_media_geral_turma_com_um_aluno(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        media = calcular_media_geral_da_turma(alunos)

        self.assertEqual(media, 8)


class TestContarSituacoesDaTurma(unittest.TestCase):

    def test_contar_situacoes_da_turma(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)
        adicionar_aluno(alunos, "Maria", 5, 6, 6)
        adicionar_aluno(alunos, "Carlos", 4, 5, 3)

        resultados = contar_situacoes_da_turma(alunos)

        self.assertEqual(resultados["Aprovado"], 1)
        self.assertEqual(resultados["Recuperação"], 1)
        self.assertEqual(resultados["Reprovado"], 1)

    def test_contar_situacoes_turma_vazia(self):
        alunos = []

        resultados = contar_situacoes_da_turma(alunos)

        self.assertEqual(resultados["Aprovado"], 0)
        self.assertEqual(resultados["Recuperação"], 0)
        self.assertEqual(resultados["Reprovado"], 0)

    def test_contar_varios_alunos_na_mesma_situacao(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)
        adicionar_aluno(alunos, "Maria", 5, 6, 6)
        adicionar_aluno(alunos, "Carlos", 4, 5, 3)
        adicionar_aluno(alunos, "Ana", 9, 8, 10)
        adicionar_aluno(alunos, "Pedro", 6, 5, 7)

        resultados = contar_situacoes_da_turma(alunos)

        self.assertEqual(resultados["Aprovado"], 2)
        self.assertEqual(resultados["Recuperação"], 2)
        self.assertEqual(resultados["Reprovado"], 1)


class TestMelhoresAlunosDaTurma(unittest.TestCase):

    def test_melhores_alunos_sem_empate(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)
        adicionar_aluno(alunos, "Maria", 5, 6, 6)
        adicionar_aluno(alunos, "Carlos", 4, 5, 3)

        melhores_alunos = melhores_alunos_da_turma(alunos)

        self.assertEqual(len(melhores_alunos), 1)
        self.assertEqual(melhores_alunos[0]["nome"], "Juan")
        self.assertEqual(melhores_alunos[0]["media"], 8)
        self.assertEqual(melhores_alunos[0]["situacao"], "Aprovado")

    def test_melhores_alunos_vazia(self):
        alunos = []

        melhores_alunos = melhores_alunos_da_turma(alunos)

        self.assertIsNone(melhores_alunos)

    def test_melhores_alunos_com_empate(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)
        adicionar_aluno(alunos, "Maria", 8, 7, 9)
        adicionar_aluno(alunos, "Carlos", 4, 5, 3)

        melhores_alunos = melhores_alunos_da_turma(alunos)

        self.assertEqual(len(melhores_alunos), 2)
        self.assertEqual(melhores_alunos[0]["nome"], "Juan")
        self.assertEqual(melhores_alunos[1]["nome"], "Maria")
        self.assertEqual(melhores_alunos[0]["media"], 8)
        self.assertEqual(melhores_alunos[1]["media"], 8)
        self.assertEqual(melhores_alunos[0]["situacao"], "Aprovado")
        self.assertEqual(melhores_alunos[1]["situacao"], "Aprovado")

    def test_melhores_alunos_nova_maior_media(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 8, 7, 9)
        adicionar_aluno(alunos, "Maria", 8, 7, 9)
        adicionar_aluno(alunos, "Carlos", 10, 10, 10)

        melhores_alunos = melhores_alunos_da_turma(alunos)

        self.assertEqual(len(melhores_alunos), 1)
        self.assertEqual(melhores_alunos[0]["nome"], "Carlos")
        self.assertEqual(melhores_alunos[0]["media"], 10)
        self.assertEqual(melhores_alunos[0]["situacao"], "Aprovado")


class TestOrdenarAlunosPorMedia(unittest.TestCase):

    def test_ordenar_alunos_por_media(self):
        alunos = []

        adicionar_aluno(alunos, "Carlos", 4, 5, 3)
        adicionar_aluno(alunos, "Maria", 5, 6, 6)
        adicionar_aluno(alunos, "Juan", 8, 7, 9)

        ranking = ordenar_alunos_por_media(alunos)

        self.assertEqual(ranking[0]["nome"], "Juan")
        self.assertEqual(ranking[1]["nome"], "Maria")
        self.assertEqual(ranking[2]["nome"], "Carlos")

    def test_ordenar_alunos_por_media_turma_vazia(self):
        alunos = []

        ranking = ordenar_alunos_por_media(alunos)

        self.assertEqual(ranking, [])

    def test_ordenar_alunos_com_lista_original(self):
        alunos = []

        adicionar_aluno(alunos, "Carlos", 4, 5, 3)
        adicionar_aluno(alunos, "Juan", 8, 7, 9)
        adicionar_aluno(alunos, "Maria", 5, 6, 6)

        ranking = ordenar_alunos_por_media(alunos)

        self.assertEqual(ranking[0]["nome"], "Juan")
        self.assertEqual(ranking[1]["nome"], "Maria")
        self.assertEqual(ranking[2]["nome"], "Carlos")

        self.assertEqual(alunos[0]["nome"], "Carlos")
        self.assertEqual(alunos[1]["nome"], "Juan")
        self.assertEqual(alunos[2]["nome"], "Maria")


class TestBuscarAlunoPorMedia(unittest.TestCase):

    def test_buscar_aluno_por_media(self):
        lista_alunos = []

        adicionar_aluno(lista_alunos, "Juan", 9, 8, 7)
        adicionar_aluno(lista_alunos, "Maria", 7, 8, 9)
        adicionar_aluno(lista_alunos, "Carlos", 5, 6, 7)

        resultado = buscar_aluno_por_media(lista_alunos, 8)

        self.assertEqual(resultado[0]["nome"], "Juan")
        self.assertEqual(resultado[1]["nome"], "Maria")

    def test_buscar_aluno_por_media_com_empate(self):
        alunos = []

        adicionar_aluno(alunos, "Juan", 9, 8, 7)
        adicionar_aluno(alunos, "Maria", 7, 8, 9)
        adicionar_aluno(alunos, "Carlos", 5, 6, 7)

        ranking = ordenar_alunos_por_media(alunos)

        self.assertEqual(ranking[0]["nome"], "Juan")
        self.assertEqual(ranking[1]["nome"], "Maria")
        self.assertEqual(ranking[2]["nome"], "Carlos")

    def test_buscar_aluno_por_media_sem_resultado(self):
        lista_alunos = []

        adicionar_aluno(lista_alunos, "Juan", 10, 7, 10)
        adicionar_aluno(lista_alunos, "Maria", 10, 8, 9)
        adicionar_aluno(lista_alunos, "Carlos", 10, 10, 9)

        resultado = buscar_aluno_por_media(lista_alunos, 10)

        self.assertEqual(resultado, [])

    def test_buscar_aluno_por_media_turma_vazia(self):
        lista_alunos = []

        resultado = buscar_aluno_por_media(lista_alunos, 8)

        self.assertEqual(resultado, [])

    def test_buscar_alunos_por_media_com_media_decimal(self):
        lista_alunos = []

        adicionar_aluno(lista_alunos, "Juan", 8.5, 7.2, 9.1)
        adicionar_aluno(lista_alunos, "Maria", 7.5, 8.3, 9.2)
        adicionar_aluno(lista_alunos, "Carlos", 6.0, 6.5, 7.0)

        resultado = buscar_aluno_por_media(lista_alunos, 8.3)

        self.assertEqual(len(resultado), 2)
        self.assertEqual(resultado[0]["nome"], "Juan")
        self.assertEqual(resultado[1]["nome"], "Maria")

    def test_buscar_aluno_por_media_com_media_decimal(self):
        lista_alunos = []

        adicionar_aluno(lista_alunos, "Juan", 8.5, 7.2, 9.1)
        adicionar_aluno(lista_alunos, "Maria", 7.5, 8.3, 9.2)
        adicionar_aluno(lista_alunos, "Carlos", 6.0, 6.5, 7.0)

        resultado = buscar_aluno_por_media(lista_alunos, 6.5)

        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0]["nome"], "Carlos")

    def test_buscar_aluno_por_media_com_media_decimal_sem_resultado(self):
        lista_alunos = []

        adicionar_aluno(lista_alunos, "Juan", 8.5, 7.2, 9.1)
        adicionar_aluno(lista_alunos, "Maria", 7.5, 8.3, 9.2)
        adicionar_aluno(lista_alunos, "Carlos", 6.0, 6.5, 7.0)

        resultado = buscar_aluno_por_media(lista_alunos, 7.0)

        self.assertEqual(resultado, [])


if __name__ == "__main__":
    unittest.main()
