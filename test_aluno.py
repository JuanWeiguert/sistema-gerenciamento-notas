import pytest
from aluno import calcular_media, melhores_alunos_da_turma, verificar_situacao, gerar_boletim, adicionar_aluno, buscar_aluno, remover_aluno, atualizar_notas, calcular_media_geral_da_turma, contar_situacoes_da_turma, melhores_alunos_da_turma, ordenar_alunos_por_media, validar_nome, validar_nota, buscar_aluno_por_media

def test_calcular_media():

    resultado = calcular_media(8, 7, 9)

    assert resultado == 8

def test_calcular_media_vazias():
    with pytest.raises(ValueError):
        calcular_media(None, None, None)

def test_calcular_media_none():
    casos = [
        (None, 7, 9),
        (8, None, 9),
        (8, 7, None)
    ]

    for notas in casos:
        with pytest.raises(ValueError, match="Nenhuma das notas pode ser None"):
            calcular_media(*notas)

def test_calcular_primeira_media_negativa():

    with pytest.raises(ValueError):
        calcular_media(-1, 7, 9)

def test_calcular_segunda_media_negativa():

     with pytest.raises(ValueError):
            calcular_media(1, -7, 9)

def test_calcular_terceira_media_negativa():

     with pytest.raises(ValueError):
            calcular_media(1, 7, -9)

def test_calcular_primeira_da_media_maior_que_dez():

    with pytest.raises(ValueError):
        calcular_media(11, 7, 9)

def test_calcular_segunda_da_media_maior_que_dez():

    with pytest.raises(ValueError):
        calcular_media(7, 11, 9)

def test_calcular_terceira_da_media_maior_que_dez():

    with pytest.raises(ValueError):
        calcular_media(7, 9, 11)

def test_calcular_media_decimal():

    resultado = calcular_media(8.5, 7.2, 9.1)

    assert resultado == pytest.approx((8.5 + 7.2 + 9.1) / 3, rel=1e-9)

def test_calcular_media_texto():

    with pytest.raises(ValueError):
        calcular_media("oito", 7, 9)

def test_calcular_media_notas_zero():

    resultado = calcular_media(0, 0, 0)
    assert resultado == 0

def test_calcular_media_notas_dez():

    resultado = calcular_media(10, 10, 10)
    assert resultado == 10

def test_calcular_segunda_media_negativa_proxima_de_zero():
    with pytest.raises(ValueError):
        calcular_media(8, -0.5, 9)

def test_calcular_terceira_media_negativa_proxima_de_zero():
    with pytest.raises(ValueError):
        calcular_media(8, 7, -0.5)

def test_calcular_media_nao_acumula_erro_de_float():
    assert calcular_media(0.2, 8.2, 6.6) == 5.0
    assert calcular_media(6.6, 9.7, 4.7) == 7.0


def test_validar_nota_none():

    with pytest.raises(ValueError):
        validar_nota(None)

def test_validar_nota_zero():

    validar_nota(0)

def test_validar_nota_dez():

    validar_nota(10)

def test_validar_nota_texto():

    with pytest.raises(ValueError):
        validar_nota("sete")

def test_validar_nota_decimal_valida():
    validar_nota(8.5)

def test_validar_nota_decimal():

    with pytest.raises(ValueError):
        validar_nota(11.5)

def test_validar_nota_negativa():

    with pytest.raises(ValueError):
        validar_nota(-1)

def test_validar_nota_string_vazia():
    with pytest.raises(ValueError, match="A nota não pode ficar vazia"):
        validar_nota("")

def test_validar_nota_string_com_espacos():
    with pytest.raises(ValueError,  match="A nota não pode ficar vazia"):
        validar_nota("   ")

def test_validar_nota_com_uma_casa_decimal():
    validar_nota(7.5)

def test_validar_nota_com_duas_casas_decimais():
    with pytest.raises(ValueError):
        validar_nota(7.55)

def test_validar_nota_tipo_invalido():
    with pytest.raises(ValueError, match="A nota deve ser um número"):
        validar_nota([])

def test_validar_nota_maior_que_dez_proxima_do_limite():
    with pytest.raises(ValueError):
        validar_nota(10.5)


def test_validar_nome_valido():

        validar_nome("Juan")

def test_validar_nome_apenas_numeros():

        with pytest.raises(ValueError):
            validar_nome("1")

def test_validar_nome_vazio():

    with pytest.raises(ValueError):
        validar_nome("")

def test_validar_nome_espacos():

    with pytest.raises(ValueError):
        validar_nome("   ")

def test_validar_nome_string():

    with pytest.raises(ValueError):
        validar_nome(123)

def test_validar_nome_tamanho_maximo():

    with pytest.raises(ValueError):
        validar_nome("a" * 51)

def test_validar_nome_limite_exato():

     validar_nome("a" * 50)


def test_aluno_aprovado():

    resultado = verificar_situacao(8, 7, 9)
    assert resultado == "Aprovado"

def test_aluno_reprovado():

   resultado = verificar_situacao(4, 5, 3)

   assert resultado == "Reprovado"

def test_aluno_media_abaixo_de_cinco_proximo_do_limite():

    resultado = verificar_situacao(4.9, 4.8, 4.7)
    assert resultado == "Reprovado"

def test_aluno_com_media_sete():

     resultado = verificar_situacao(7, 7, 7)

     assert resultado == "Aprovado"

def test_aluno_em_recuperacao():

      resultado = verificar_situacao(5, 6, 6)

      assert resultado == "Recuperação"

def test_aluno_com_media_cinco():

    resultado = verificar_situacao(5, 5, 5)

    assert resultado == "Recuperação"

def test_nota_maior_que_dez_dar_erro():

    with pytest.raises(ValueError):
        verificar_situacao(11, 8, 9)

def test_nota_negativa_dar_erro():

    with pytest.raises(ValueError):
        verificar_situacao(-1, 8, 9)

def test_segunda_nota_maior_que_dez_dar_erro():

    with pytest.raises(ValueError):
        verificar_situacao(8, 11, 9)

def test_segunda_nota_negativa_dar_erro():

    with pytest.raises(ValueError):
        verificar_situacao(8, -1, 9)

def test_terceira_nota_maior_que_dez_dar_erro():

    with pytest.raises(ValueError):
        verificar_situacao(8, 7, 11)

def test_terceira_nota_negativa_dar_erro():

    with pytest.raises(ValueError):
        verificar_situacao(8, 7, -1)


@pytest.mark.parametrize("n1, n2, n3, esperado", [
    (0.2, 8.2, 6.6, "Recuperação"),  # soma 15,0: antes dava 4.999999999999999
    (0.2, 8.7, 6.1, "Recuperação"),
    (6.6, 9.7, 4.7, "Aprovado"),     # soma 21,0: antes dava 6.999999999999999
    (7.1, 9.2, 4.7, "Aprovado"),
    (4, 5, 5, "Reprovado"),          # média 4,666...: logo abaixo do 5
    (6.9, 7, 7, "Recuperação"),      # média 6,966...: logo abaixo do 7
])
def test_situacao_nas_fronteiras_com_decimais(n1, n2, n3, esperado):
    assert verificar_situacao(n1, n2, n3) == esperado


def test_gerar_boletim_aluno_aprovado():

    boletim = gerar_boletim("Juan", 8, 7, 9) # media = 8, aprovado

    assert boletim["nome"] == "Juan"
    assert boletim["media"] == 8
    assert boletim["situacao"] == "Aprovado"

def test_gerar_boletim_aluno_reprovado():

    boletim = gerar_boletim("Carlos", 4, 5, 3) # media = 4, reprovado

    assert boletim["nome"] == "Carlos"
    assert boletim["media"] == 4
    assert boletim["situacao"] == "Reprovado"

def test_gerar_boletim_com_notas():

    boletim = gerar_boletim("Maria", 5, 6, 6) # media = 5.67, recuperação
    assert boletim["nome"] == "Maria"
    assert boletim["nota1"] == 5
    assert boletim["nota2"] == 6
    assert boletim["nota3"] == 6
    assert boletim["media"] == 17 / 3
    assert boletim["situacao"] == "Recuperação"

def test_gerar_boletim_nome_vazio_deve_dar_erro():

    with pytest.raises(ValueError):
        gerar_boletim("  ", 8, 7, 9)

def test_gerar_boletim_nome_maior_que_50_caracteres_deve_dar_erro():

    with pytest.raises(ValueError):
        gerar_boletim("a" * 51, 8, 7, 9)

def test_gerar_boletim_nota_invalida():

    with pytest.raises(ValueError):
        gerar_boletim("Juan", 11, 7, 9)

def test_gerar_boletim_grava_media_sem_erro_de_float():
    boletim = gerar_boletim("Ana", 0.2, 8.2, 6.6)

    assert boletim["media"] == 5.0
    assert boletim["situacao"] == "Recuperação"


def test_adicionar_aluno_na_lista():

    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9) # media = 8, aprovado
    assert len(alunos) == 1
    assert alunos[0]["nome"] == "Juan"
    assert alunos[0]["media"] == 8
    assert alunos[0]["situacao"] == "Aprovado"

def test_adicionar_aluno_lista_com_alunos_existentes():
    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9) # media = 8, aprovado
    adicionar_aluno(alunos, "Maria", 5, 6, 6) # media = 5.67, recuperação

    assert len(alunos) == 2
    assert alunos[0]["nome"] == "Juan"
    assert alunos[1]["nome"] == "Maria"

def test_adicionar_aluno_nota_invalida():
    alunos = []

    with pytest.raises(ValueError):
        adicionar_aluno(alunos, "Juan", 11, 7, 9) # nota inválida

    assert len(alunos) == 0

def test_adicionar_aluno_nome_igual():
    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9) # media = 8, aprovado

    with pytest.raises(ValueError):
        adicionar_aluno(alunos, "Juan", 4, 5, 3)

    assert len(alunos) == 1
    assert alunos[0]["nome"] == "Juan"

def test_adicionar_aluno_nome_igual_maiusculas_minusculas():
    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9) # media = 8, aprovado

    with pytest.raises(ValueError):
        adicionar_aluno(alunos, "JUAN", 4, 5, 3)

    assert len(alunos) == 1
    assert alunos[0]["nome"] == "Juan"

def test_adicionar_aluno_retorna_lista_atualizada():
    alunos = []

    resultado = adicionar_aluno(alunos, "Juan", 8, 7, 9)

    assert resultado is alunos
    assert len(resultado) == 1
    assert resultado[0]["nome"] == "Juan"


def test_buscar_aluno_pelo_nome():

    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)
    adicionar_aluno(alunos, "Maria", 5, 6, 6)

    aluno_encontrado = buscar_aluno(alunos, "Maria")

    assert aluno_encontrado["nome"] == "Maria"
    assert aluno_encontrado["media"] == 17 / 3
    assert aluno_encontrado["situacao"] == "Recuperação"

def test_buscar_aluno_inexistente():

    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)

    aluno = buscar_aluno(alunos, "Carlos")

    assert aluno is None

def test_buscar_aluno_com_apenas_espacos_deve_dar_erro():

    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)

    with pytest.raises(ValueError):
        buscar_aluno(alunos, "  ")

def test_buscar_aluno_ignora_maiusculas_minusculas():
    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)
    aluno_encontrado = buscar_aluno(alunos, "jUaN")

    assert aluno_encontrado is not None
    assert aluno_encontrado["nome"] == "Juan"

def test_buscar_aluno_ignora_acentos():
    alunos = []

    adicionar_aluno(alunos, "João Pedro", 5, 6, 6)

    aluno_encontrado = buscar_aluno(alunos, "Joao Pedro")

    assert aluno_encontrado is not None
    assert aluno_encontrado["nome"] == "João Pedro"

def test_buscar_aluno_com_diferencas_de_maiusculas_e_acentos():
    alunos = []

    adicionar_aluno(alunos, "José Antônio", 5, 6, 6)

    aluno_encontrado = buscar_aluno(alunos, "JOSE ANTONIO")

    assert aluno_encontrado is not None
    assert aluno_encontrado["nome"] == "José Antônio"

def test_buscar_aluno_com_acentos_e_espacos():
    alunos = []

    adicionar_aluno(alunos, "José Antônio", 5, 6, 6)

    aluno_encontrado = buscar_aluno(alunos, "  jose antonio  ")

    assert aluno_encontrado is not None
    assert aluno_encontrado["nome"] == "José Antônio"


def test_remover_aluno_da_lista():

    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)
    adicionar_aluno(alunos, "Maria", 5, 6, 6)

    aluno_removido = remover_aluno(alunos, "Maria")

    assert aluno_removido["nome"] == "Maria"
    assert aluno_removido["media"] == 17 / 3

    assert len(alunos) == 1
    assert alunos[0]["nome"] == "Juan"

def test_remover_aluno_inexistente():
    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)

    with pytest.raises(ValueError):
        remover_aluno(alunos, "Carlos")

    assert len(alunos) == 1

def test_remover_aluno_inexistente2():
    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)

    with pytest.raises(ValueError):
        remover_aluno(alunos, "d")

    assert len(alunos) == 1

def test_remover_unico_aluno():
    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)

    remover_aluno(alunos, "Juan")

    assert len(alunos) == 0


def test_atualizar_notas_do_aluno():

    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9) # media = 8, aprovado

    aluno = atualizar_notas(alunos, "Juan", 4, 6, 9) # media = 6.33, recuperação

    assert aluno ["nome"] == "Juan"
    assert aluno["nota1"] == 4
    assert aluno["nota2"] == 6
    assert aluno["nota3"] == 9
    assert aluno["media"] == 19 / 3
    assert aluno["situacao"] == "Recuperação"
    assert buscar_aluno(alunos, "Juan") is aluno

def test_atualizar_notas_aluno_inexistente():

    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)

    resultado = atualizar_notas(alunos, "Carlos", 4, 6, 9)

    assert resultado is None

def test_atualizar_notas_maior_que_10_deve_dar_erro():

    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)

    with pytest.raises(ValueError):
        atualizar_notas(alunos, "Juan", 12, 6, 9)

def test_atualizar_notas_com_nota_negativa_deve_dar_erro():

    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)

    with pytest.raises(ValueError):
        atualizar_notas(alunos, "Juan", -1, 6, 9)

def test_atualizar_notas_com_nome_vazio_deve_dar_erro():
    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)

    with pytest.raises(ValueError):
        atualizar_notas(alunos, "  ", 4, 6, 9)

def test_atualizar_notas_invalidas_nao_altera_aluno():
    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)

    with pytest.raises(ValueError):
       atualizar_notas(alunos, "Juan", 12, 6, 9)

    aluno = buscar_aluno(alunos, "Juan")

    assert aluno["nota1"] == 8
    assert aluno["nota2"] == 7
    assert aluno["nota3"] == 9
    assert aluno["media"] == 8
    assert aluno["situacao"] == "Aprovado"


def test_calcular_media_geral_da_turma():

    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9) # media = 8, aprovado
    adicionar_aluno(alunos, "Maria", 5, 6, 6) # media = 5.67, recuperação
    adicionar_aluno(alunos, "Carlos", 4, 5, 3) # media = 4, reprovado

    media = calcular_media_geral_da_turma(alunos)

    assert media == (8 + (17 / 3) + (12 / 3)) / 3

def test_calcular_media_geral_turma_vazia():

    alunos = []

    media = calcular_media_geral_da_turma(alunos)

    assert media == 0

def test_calcular_media_geral_turma_com_um_aluno():

    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9) # media = 8, aprovado

    media = calcular_media_geral_da_turma(alunos)

    assert media == 8


def test_contar_situações_da_turma():

    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)  # media = 8, aprovado
    adicionar_aluno(alunos, "Maria", 5, 6, 6)  # media = 5.67, recuperação
    adicionar_aluno(alunos, "Carlos", 4, 5, 3)  # media = 4, reprovado

    resultados = contar_situacoes_da_turma(alunos)

    assert resultados["Aprovado"] == 1
    assert resultados["Recuperação"] == 1
    assert resultados["Reprovado"] == 1

def test_contar_situacoes_turma_vazia():
    alunos = []

    resultados = contar_situacoes_da_turma(alunos)

    assert resultados["Aprovado"] == 0
    assert resultados["Recuperação"] == 0
    assert resultados["Reprovado"] == 0

def test_contar_varios_alunos_na_mesma_situacao():
    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)  # media = 8, aprovado
    adicionar_aluno(alunos, "Maria", 5, 6, 6)  # media = 5.67, recuperação
    adicionar_aluno(alunos, "Carlos", 4, 5, 3)  # media = 4, reprovado
    adicionar_aluno(alunos, "Ana", 9, 8, 10)   # media = 9, aprovado
    adicionar_aluno(alunos, "Pedro", 6, 5, 7)   # media = 6, recuperação

    resultados = contar_situacoes_da_turma(alunos)

    assert resultados["Aprovado"] == 2
    assert resultados["Recuperação"] == 2
    assert resultados["Reprovado"] == 1


def test_melhores_alunos_sem_empate():

    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)  # media = 8, aprovado
    adicionar_aluno(alunos, "Maria", 5, 6, 6)  # media = 5.67, recuperação
    adicionar_aluno(alunos, "Carlos", 4, 5, 3)  # media = 4, reprovado

    melhores_alunos = melhores_alunos_da_turma(alunos)

    assert len(melhores_alunos) == 1
    assert melhores_alunos[0]["nome"] == "Juan"
    assert melhores_alunos[0]["media"] == 8
    assert melhores_alunos[0]["situacao"] == "Aprovado"

def test_melhores_alunos_vazia():

    alunos = []

    melhores_alunos = melhores_alunos_da_turma(alunos)

    assert melhores_alunos is None

def test_melhores_alunos_com_empate():
    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)  # media = 8, aprovado
    adicionar_aluno(alunos, "Maria", 8, 7, 9)  # media = 8, aprovado
    adicionar_aluno(alunos, "Carlos", 4, 5, 3)  # media = 4, reprovado

    melhores_alunos = melhores_alunos_da_turma(alunos)

    assert len(melhores_alunos) == 2
    assert melhores_alunos[0]["nome"] == "Juan"
    assert melhores_alunos[1]["nome"] == "Maria"
    assert melhores_alunos[0]["media"] == 8
    assert melhores_alunos[1]["media"] == 8
    assert melhores_alunos[0]["situacao"] == "Aprovado"
    assert melhores_alunos[1]["situacao"] == "Aprovado"

def test_melhores_alunos_nova_maior_media():
    alunos = []

    adicionar_aluno(alunos, "Juan", 8, 7, 9)    # media = 8
    adicionar_aluno(alunos, "Maria", 8, 7, 9)   # media = 8
    adicionar_aluno(alunos, "Carlos", 10, 10, 10)  # media = 10

    melhores_alunos = melhores_alunos_da_turma(alunos)

    assert len(melhores_alunos) == 1
    assert melhores_alunos[0]["nome"] == "Carlos"
    assert melhores_alunos[0]["media"] == 10
    assert melhores_alunos[0]["situacao"] == "Aprovado"


def test_ordenar_alunos_por_media():

    alunos = []

    adicionar_aluno(alunos, "Carlos", 4, 5, 3)  # media = 4
    adicionar_aluno(alunos, "Maria", 5, 6, 6)  # media = 5.67
    adicionar_aluno(alunos, "Juan", 8, 7, 9)  # media = 8

    ranking = ordenar_alunos_por_media(alunos)

    assert ranking[0]["nome"] == "Juan"
    assert ranking[1]["nome"] == "Maria"
    assert ranking[2]["nome"] == "Carlos"

def test_ordenar_alunos_por_media_turma_vazia():

    alunos = []

    ranking = ordenar_alunos_por_media(alunos)

    assert ranking == []

def test_ordenar_alunos_com_lista_original():

    alunos = []

    adicionar_aluno(alunos, "Carlos", 4, 5, 3)  # media = 4
    adicionar_aluno(alunos, "Juan", 8, 7, 9)   # media = 8
    adicionar_aluno(alunos, "Maria", 5, 6, 6)  # media = 5.67

    ranking = ordenar_alunos_por_media(alunos)

    assert ranking[0]["nome"] == "Juan"
    assert ranking[1]["nome"] == "Maria"
    assert ranking[2]["nome"] == "Carlos"

    assert alunos[0]["nome"] == "Carlos"
    assert alunos[1]["nome"] == "Juan"
    assert alunos[2]["nome"] == "Maria"


def test_buscar_aluno_por_media():

    lista_alunos = []

    adicionar_aluno(lista_alunos, "Juan", 9, 8, 7)  # media = 8
    adicionar_aluno(lista_alunos, "Maria", 7, 8, 9)   # media = 8
    adicionar_aluno(lista_alunos, "Carlos", 5, 6, 7)  # media = 6

    resultado = buscar_aluno_por_media(lista_alunos, 8)

    assert resultado[0]["nome"] == "Juan"
    assert resultado[1]["nome"] == "Maria"

def test_buscar_aluno_por_media_com_empate():
    alunos = []

    adicionar_aluno(alunos, "Juan", 9, 8, 7)  # media = 8
    adicionar_aluno(alunos, "Maria", 7, 8, 9)   # media = 8
    adicionar_aluno(alunos, "Carlos", 5, 6, 7)  # media = 6

    ranking = ordenar_alunos_por_media(alunos)

    assert ranking[0]["nome"] == "Juan"
    assert ranking[1]["nome"] == "Maria"
    assert ranking[2]["nome"] == "Carlos"

def test_buscar_aluno_por_media_sem_resultado():

    lista_alunos = []

    adicionar_aluno(lista_alunos, "Juan", 10, 7, 10)  # media = 9
    adicionar_aluno(lista_alunos, "Maria", 10, 8, 9)   # media = 9
    adicionar_aluno(lista_alunos, "Carlos", 10, 10, 9)  # media = 9.67

    resultado = buscar_aluno_por_media(lista_alunos, 10)

    assert resultado == []

def test_buscar_aluno_por_media_turma_vazia():

    lista_alunos = []

    resultado = buscar_aluno_por_media(lista_alunos, 8)

    assert resultado == []

def test_buscar_alunos_por_media_com_media_decimal():
    lista_alunos = []

    adicionar_aluno(lista_alunos, "Juan", 8.5, 7.2, 9.1)  # media = 8.27
    adicionar_aluno(lista_alunos, "Maria", 7.5, 8.3, 9.2)   # media = 8.33
    adicionar_aluno(lista_alunos, "Carlos", 6.0, 6.5, 7.0)  # media = 6.5

    resultado = buscar_aluno_por_media(lista_alunos, 8.3)

    assert len(resultado) == 2
    assert resultado[0]["nome"] == "Juan"
    assert resultado[1]["nome"] == "Maria"
    #assert resultado[2]["nome"] == "Carlos"

def test_buscar_aluno_por_media_com_media_decimal():
    lista_alunos = []

    adicionar_aluno(lista_alunos, "Juan", 8.5, 7.2, 9.1)  # media = 8.27
    adicionar_aluno(lista_alunos, "Maria", 7.5, 8.3, 9.2)   # media = 8.33
    adicionar_aluno(lista_alunos, "Carlos", 6.0, 6.5, 7.0)  # media = 6.5

    resultado = buscar_aluno_por_media(lista_alunos, 6.5)

    assert len(resultado) == 1
    assert resultado[0]["nome"] == "Carlos"

def test_buscar_aluno_por_media_com_media_decimal_sem_resultado():
    lista_alunos = []

    adicionar_aluno(lista_alunos, "Juan", 8.5, 7.2, 9.1)  # media = 8.27
    adicionar_aluno(lista_alunos, "Maria", 7.5, 8.3, 9.2)   # media = 8.33
    adicionar_aluno(lista_alunos, "Carlos", 6.0, 6.5, 7.0)  # media = 6.5

    resultado = buscar_aluno_por_media(lista_alunos, 7.0)

    assert resultado == []