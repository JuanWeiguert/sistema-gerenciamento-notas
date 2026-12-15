import unicodedata

def calcular_media(nota1, nota2, nota3):

    if nota1 is None or nota2 is None or nota3 is None:
        raise ValueError("Nota inválida. Nenhuma das notas pode ser None.")

    if not all(isinstance(nota, (int, float)) for nota in [nota1, nota2, nota3]):
        raise ValueError("Nota inválida. Todas as notas devem ser números.")
    
    if nota1 < 0 or nota1 > 10 or nota2 < 0 or nota2 > 10 or nota3 < 0 or nota3 > 10:
        raise ValueError("Nota inválida. Todas as notas devem estar entre 0 e 10.")

    soma = nota1 + nota2 + nota3
    media = soma / 3

    return media


def normalizar_nome(nome):
    nome = unicodedata.normalize("NFD", nome)
    nome = "".join(
        caractere for caractere in nome
        if unicodedata.category(caractere) != "Mn"
    )
    return nome.strip().lower()


def validar_nota(nota):
    
    if nota is None:
        raise ValueError("Nota inválida. A nota não pode ser None.")

    if isinstance(nota, str) and not nota.strip():
        raise ValueError("Nota inválida. A nota não pode ficar vazia.")

    if isinstance(nota, str):
        try:
            nota = float(nota)
        except ValueError:
            raise ValueError("Nota inválida. A nota deve ser um número.")

    if not isinstance(nota, (int, float)):
        raise ValueError("Nota inválida. A nota deve ser um número.")

    if nota < 0 or nota > 10:
        raise ValueError("Nota inválida. A nota deve estar entre 0 e 10.")

    if round(nota, 1) != nota:
        raise ValueError("Nota inválida. A nota deve ter no máximo uma casa decimal.")


LIMITE_APROVACAO = 210    # média 7,0 → soma das 3 notas em décimos
LIMITE_RECUPERACAO = 150  # média 5,0 → soma das 3 notas em décimos

def verificar_situacao(nota1, nota2, nota3):

    for nota in [nota1, nota2, nota3]:
        validar_nota(nota)

    calcular_media(nota1, nota2, nota3)  # mantém a validação de tipo e limites

    soma_decimos = sum(round(n * 10) for n in (nota1, nota2, nota3))

    if soma_decimos >= LIMITE_APROVACAO:
        return "Aprovado"

    if soma_decimos >= LIMITE_RECUPERACAO:
        return "Recuperação"

    return "Reprovado"

    #for nota in [nota1, nota2, nota3]:
        #validar_nota(nota)

    #media = calcular_media(nota1, nota2, nota3)

    #if media >= 7:
        #return "Aprovado"
        
    #if media >= 5:
        #return "Recuperação"
   
    #return "Reprovado"


def validar_nome(nome):
    
    if not isinstance(nome, str):
        raise ValueError("Nome inválido. O nome deve ser uma string.")
 
    if not nome.strip():
        raise ValueError("Nome inválido. O nome não pode estar vazio.")

    if nome.strip().isdigit():
        raise ValueError("Nome inválido. O nome não pode conter apenas números.")

    if len(nome) > 50:
        raise ValueError("Nome inválido. O nome não pode ter mais de 50 caracteres.")


def gerar_boletim(nome, nota1, nota2, nota3):

    validar_nome(nome)

    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    media = calcular_media(nota1, nota2, nota3)

    situacao = verificar_situacao(nota1, nota2, nota3)

    boletim = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2,
        "nota3": nota3,
        "media": media,
        "situacao": situacao
    }

    return boletim


def adicionar_aluno(lista_alunos, nome, nota1, nota2, nota3):

    validar_nome(nome)
    validar_nota(nota1)
    validar_nota(nota2)
    validar_nota(nota3)

    if buscar_aluno(lista_alunos, nome) is not None:
        raise ValueError("Aluno já existe na lista.")
   
    boletim = gerar_boletim(nome, nota1, nota2, nota3)

    lista_alunos.append(boletim)

    return lista_alunos


def buscar_aluno(lista_alunos, nome):
    
    validar_nome(nome)

    nome_busca = normalizar_nome(nome)

    for aluno in lista_alunos:

        if normalizar_nome(aluno["nome"]) == nome_busca:
            return aluno 

    return None


def remover_aluno(lista_alunos, nome):
   
    validar_nome(nome)
  
    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is not None:
        lista_alunos.remove(aluno)
        return aluno

    else:
     raise ValueError("Aluno não encontrado na lista.")


def atualizar_notas(lista_alunos, nome, nova_nota1, nova_nota2, nova_nota3):
    
    validar_nome(nome)

    aluno = buscar_aluno(lista_alunos, nome)

    if aluno is None:
       return None  
    
    for nota in [nova_nota1, nova_nota2, nova_nota3]:
       validar_nota(nota)

    aluno["nota1"] = nova_nota1
    aluno["nota2"] = nova_nota2
    aluno["nota3"] = nova_nota3
    aluno["media"] = calcular_media(nova_nota1, nova_nota2, nova_nota3)
    aluno["situacao"] = verificar_situacao(nova_nota1, nova_nota2, nova_nota3)

    return aluno


def calcular_media_geral_da_turma(lista_alunos):

    if len(lista_alunos) == 0:
        return 0  
 
    soma = 0

    for aluno in lista_alunos:

        soma = soma + aluno["media"]  

    media_geral = soma / len(lista_alunos)  
    return media_geral  


def contar_situacoes_da_turma(lista_alunos):

    resultado = {
        "Aprovado": 0,
        "Recuperação": 0,
        "Reprovado": 0
    }

    for aluno in lista_alunos:
   
        situacao = aluno["situacao"]

        resultado[situacao] = resultado[situacao] + 1 

    return resultado  


def melhores_alunos_da_turma(lista_alunos):

    if len(lista_alunos) == 0:
        return None  

    melhor_aluno = lista_alunos[0]

    melhores_alunos = [melhor_aluno]  

    for aluno in lista_alunos[1:]:  

        if aluno["media"] > melhor_aluno["media"]:
            melhor_aluno = aluno  
            melhores_alunos = [aluno] 
        elif aluno["media"] == melhor_aluno["media"]:
           melhores_alunos.append(aluno) 

    return melhores_alunos


def ordenar_alunos_por_media(lista_alunos):

    ranking = lista_alunos.copy()  
    for i in range(len(ranking)): 
        for j in range(i + 1, len(ranking)): 
            if ranking[j]["media"] > ranking[i]["media"]:
                temporario = ranking[i] 
                ranking[i] = ranking[j] 
                ranking[j] = temporario 

    return ranking 


def buscar_aluno_por_media(lista_alunos, media):
    resultado = []

    for aluno in lista_alunos:
        if round(aluno["media"], 1) == round(media, 1):
            resultado.append(aluno) 

    return resultado

