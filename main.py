from aluno import adicionar_aluno, buscar_aluno, remover_aluno, atualizar_notas, calcular_media_geral_da_turma, contar_situacoes_da_turma, melhores_alunos_da_turma, ordenar_alunos_por_media, buscar_aluno_por_media, validar_nome, validar_nota 

from arquivo import carregar_alunos, salvar_alunos

import os

caminho_arquivo = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "alunos.json"
)

alunos = carregar_alunos(caminho_arquivo)

while True:
    print("\n========== MENU DE OPÇÕES ==========")
    print("1. Adicionar Aluno")
    print("2. Buscar Aluno")
    print("3. Remover Aluno")
    print("4. Atualizar Notas do Aluno")
    print("5. Consultar Média Geral da Turma")
    print("6. Contar Alunos por Situação")
    print("7. Consultar Melhores Alunos da Turma")
    print("8. Ordenar Alunos por Média")
    print("9. Buscar Aluno por Média")
    print("10. Salvar e sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":

        try:
            nome = input("Digite o nome do aluno: ")
            validar_nome(nome)

        except ValueError as e:
            print(e)
            continue
          
        try:
            entrada = input("Digite a primeira nota: ")
            validar_nota(entrada)
            nota1 = float(entrada)

            entrada = input("Digite a segunda nota: ")
            validar_nota(entrada)
            nota2 = float(entrada)

            entrada = input("Digite a terceira nota: ")
            validar_nota(entrada)
            nota3 = float(entrada)
            
        except ValueError as e:
            print(e)
            continue

        try:
            adicionar_aluno(alunos, nome, nota1, nota2, nota3)
            print(f"Aluno {nome} adicionado com sucesso!")
  
        except ValueError as e:
            print(e)

    elif opcao == "2":

        try:
            nome = input("Digite o nome do aluno: ")
            validar_nome(nome)

        except ValueError as e:
            print(e)
            continue

        aluno = buscar_aluno(alunos, nome)

        if aluno is not None:
            print("\nAluno encontrado:")
            print(f"Nome: {aluno['nome']}")
            print(f"Nota 1: {aluno['nota1']}")
            print(f"Nota 2: {aluno['nota2']}")
            print(f"Nota 3: {aluno['nota3']}")
            print(f"Média: {aluno['media']:.1f}")
            print(f"Situação: {aluno['situacao']}")
        else:
            print("Aluno não encontrado.")

    elif opcao == "3":
       
        try:
           nome = input("Digite o nome do aluno a ser removido: ")
           aluno_removido = remover_aluno(alunos, nome=nome)
           print(f"Aluno {nome} removido com sucesso!")

        except ValueError as e:
            print(e)
            continue
 
    elif opcao == "4":

        try:
            nome = input("Digite o nome do aluno: ")
            validar_nome(nome)

        except ValueError as e:
            print(e)
            continue

        aluno = buscar_aluno(alunos, nome)

        if aluno is not None:
            try:
                entrada = input("Digite a nova primeira nota: ")
                validar_nota(entrada)
                nota1 = float(entrada)
               

                entrada = input("Digite a nova segunda nota: ")
                validar_nota(entrada)
                nota2 = float(entrada)
                

                entrada = input("Digite a nova terceira nota: ")
                validar_nota(entrada)
                nota3 = float(entrada)
                
                atualizar_notas(alunos, nome, nota1, nota2, nota3)
                print(f"Notas do aluno {nome} atualizadas com sucesso!")

            except ValueError as e:
                print(e)

        else:
            print("Aluno não encontrado.")


    elif opcao == "5":

        media_geral = calcular_media_geral_da_turma(alunos)

        print(f"Média geral da turma: {media_geral:.1f}")

    elif opcao == "6":

        if len(alunos) > 0:
            
            situacoes = contar_situacoes_da_turma(alunos)

            print("Contagem de alunos por situação:")
            for situacao, quantidade in situacoes.items():
                print(f"{situacao}: {quantidade}")

        else:
            print("Não existem alunos cadastrados.")

    elif opcao == "7":
        
        melhores_alunos = melhores_alunos_da_turma(alunos)

        if melhores_alunos:
            print("Melhores alunos da turma:")
            for aluno in melhores_alunos:
                print(f"Nome: {aluno['nome']}, Média: {aluno['media']:.1f}")
        else:
            print("Não existem alunos cadastrados.")

    elif opcao == "8":
        if len(alunos) > 0:
           
            alunos_ordenados = ordenar_alunos_por_media(alunos)

            print("Alunos ordenados por média:")
            for aluno in alunos_ordenados:
                print(f"Nome: {aluno['nome']}, Média: {aluno['media']:.1f}")
        else:
            print("Não existem alunos cadastrados.")

    elif opcao == "9":  
        
        try:
           media = float(input("Digite a média a ser buscada: "))
           validar_nota(media)  
        except ValueError:
           print("Digite uma média válida.")
           continue

        aluno_encontrados = buscar_aluno_por_media(alunos, media)

        if aluno_encontrados:
            print("Alunos encontrados:")
            for aluno in aluno_encontrados:
                print(f"Nome: {aluno['nome']}, Média: {aluno['media']:.1f}")

        else:
            print("Nenhum aluno encontrado com a média especificada.")

    elif opcao == "10":

        salvar_alunos(alunos, caminho_arquivo)

        print("Saindo do programa...")
        break

    else:
        print("Opção inválida. Tente novamente.")

    