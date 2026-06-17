#  Código sem refatoração, apenas a implementação das funções necessárias para passar os testes

# Define uma função chamada verificar_situacao
# Ela recebe três notas como parâmetros
## if media >= 7:

        # Se for maior ou igual a 7, retorna Aprovado
        ##return "Aprovado"

    # Caso contrário, retorna Reprovado
    ##return "Reprovado"

# Define uma função chamada verificar_situacao
# Ela recebe três notas como parâmetros

def calcular_media(nota1, nota2, nota3):

     # Soma as três notas recebidas
    soma = nota1 + nota2 + nota3

    # Divide a soma por 3 para obter a média
    media = soma / 3

    # Retorna o valor da média
    return media

# A função responsável por verificar a situação do aluno 
def verificar_situacao(nota1, nota2, nota3):
    # Calcula a média das notas
    media = calcular_media(nota1, nota2, nota3)

    # Verifica se a média é suficiente para aprovação
    if media >= 7:
        
        # Se a média for 7 ou mais, o aluno está aprovado
        return "Aprovado"
    
    # Se a média for menor que 7, o aluno está reprovado
    return "Reprovado"