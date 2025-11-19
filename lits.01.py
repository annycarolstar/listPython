 #print("Lista de Frutas")
#frutas = ["Maça", "Banana", "Uva", "Pera", "Morango", "Tangerina", "Laranja", "Maracujá", "Kiwi", "Tomate"]
#for fruta in frutas:
    #print(fruta)
#print("------------------------------------")
#print(frutas[6])
#print("-------------------------------------")
#frutas.append("Abacaxi")
#for fruta in frutas:
    #print(fruta)
#print("-----------------------------------")
#frutas.insert(8, "Goiaba")
#for fruta in frutas:
    #print(fruta)

#N1=int(input("Digite a primeira nota: "))
#N2=int(input("Digite a segunda nota: "))
#N3=int(input("Digite a terceira nota: "))
#N4=int(input("Digit a quarta nota: "))
#notas:N1+N2+N3+N4
#media = sum(notas)/4
#if media >= 7:
    #nota_final = float(input("Digite a nota da prova final: "))
    #media_final = (media + nota_final) / 2
    #print(f"Média final: {media_final:.2f}")
#if media_final >= 5:
    #print("Aprovado")
#else:
    #print("reprovado")

#import random
#original = "Anny, Alice, Amanda, Antônio, Daniel, Danilo, Eduardo, Fernanda, Mariane, Vitória, Lara, Samuel, Raissa, Tiago, Emilly, Kemmily"
##lista_original = original.split(", ")
#nova_lista = []
#while lista_original:
    #nome_sorteado = random.choice(lista_original)
    #nova_lista.append(nome_sorteado)
    #lista_original.remove(nome_sorteado)
#print(f"lista_original={lista_original}, nova_lista={nova_lista}")


#itens = []

#while True:
    #print("\n--- Menu ---")
    #print("1 - Adicionar item")
    #print("2 - Remover item")
    #print("3 - Mostrar lista")
    #print("4 - Sair")

    #escolha = input("Escolha: ")

    #if escolha == '1':
        #item = input("Digite o item a ser adicionado: ")
        #itens.append(item)
        #print(f"'{item}' foi adicionado à lista.")

    #elif escolha == '2':
        #if not itens:
            #print("A lista está vazia. Não há itens para remover.")
        #else:
            #item_remover = input("Digite o item a ser removido: ")
            #if item_remover in itens:
                #itens.remove(item_remover)
                #print(f"'{item_remover}' foi removido da lista.")
            #else:
                #print(f"'{item_remover}' não foi encontrado na lista.")

    #elif escolha == '3':
        #if not itens:
            #print("A lista está vazia.")
        #else:
            #print("\n--- Itens na lista ---")
            #for i, item in enumerate(itens, 1):
                #print(f"{i}. {item}")

   #elif escolha == '4':
        #print("Saindo do programa. Até logo!")
        #break

    #else:
        #print("Opção inválida. Tente novamente.")


#alunos = []
#qtd_alunos = int(input("Quantos alunos deseja adicionar a lista principal?"))
#for aluno in range(qtd_alunos):
    #nome = (input("Nome do aluno {i+1}: "))
    #alunos.append(nome)
#novos_alunos = []
#qtd_novos = int(input("\nQuantos novos alunos deseja adicionar? "))
#for i in range(qtd_novos):
    #nome = input(f"Digite o nome do novo aluno {i + 1}: ")
    #novos_alunos.append(nome)
    #alunos.append(novos_alunos)
    #print("\nLista final de alunos:")
    #print(alunos)

#import random

#linhas = 2
#colunas = 3

#matriz = []

#for i in range(linhas):
    #linha = []
    #for j in range(colunas):
        #linha.append(round(random.random(), 2))
    #matriz.append(linha)

#for linha in matriz:
    #print(linha)

# random
#diagonal
#linhas = int(input("Digite o número de linhas: "))
#colunas = int(input("Digite o número de colunas: "))

#matriz = []
#for i in range(linhas):
    #linha = []
    #for j in range(colunas):
        #linha.append(random.)

#m não nula ou não nula

#import random

#colunas = int(input("Colnas"))
#linhas = int(input("Linhas"))
#m = []
#for c in range(colunas):
 #   e = []
  #  for l in range(linhas):
   #     e.append(random.randint(0, 1))
    #    m.append(e)





