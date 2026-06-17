#  Código sem refatoração, apenas a implementação das funções necessárias para passar os testes

# Importa a função que queremos testar
# Esse arquivo ainda não existe, então o teste vai falhar no começo
##from aluno import verificar_situacao


# Teste para aluno aprovado
##def test_aluno_aprovado():
    # Chama a função passando três notas
    ##resultado = verificar_situacao(8, 7, 9)

    # Verifica se o resultado esperado é "Aprovado"
    ##assert resultado == "Aprovado"


# Teste para aluno reprovado
##def test_resposta_errada():
    # A média dessas notas é 10
    ##resultado = verificar_situacao(10, 10, 10)

    # Esse teste está errado de propósito
    # O correto seria "Aprovado"
    ##assert resultado == "Reprovado"





# Importa a função que queremos testar
# Esse arquivo ainda não existe, então o teste vai falhar no começo
from aluno import calcular_media, verificar_situacao


# Testa se a média está sendo calculada corretamente
def test_calcular_media():
    
    # Chama a função passando três notas
    resultado = calcular_media(8, 7, 9)

    # Verifica se o resultado esperado é 8
    assert resultado == 8

# Testa aluno aprovado
def test_aluno_aprovado():

    # Verifica a situação com média acima de 7
    resultado = verificar_situacao(8, 7, 9)

    # O resultado esperado é Aprovado
    assert resultado == "Aprovado"

# Teste para aluno reprovado
def test_aluno_reprovado():

   # Verifica a situação com média abaixo de 7
    resultado = verificar_situacao(4, 5, 3)

    # Verifica se o resultado esperado é "Reprovado"
    assert resultado == "Reprovado"


## Testa aluno exatamente com média 7
def test_aluno_com_media_sete():

    # Verifica a situação com média exatamente 7
    resultado = verificar_situacao(7, 7, 7)

    # Média 7 também é aprovação
    assert resultado == "Aprovado"