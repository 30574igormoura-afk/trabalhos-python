def calcular_media(notas):
    media = sum(notas) / len(notas)
    return media


def contar_positivas(notas):
    contador = 0

    for nota in notas:
        if nota >= 10:
            contador = contador + 1

    return contador


def contar_bons(notas):
    contador = 0

    for nota in notas:
        if nota >= 14 and nota <= 17:
            contador = contador + 1

    return contador


def contar_excelentes(notas):
    contador = 0

    for nota in notas:
        if nota >= 18 and nota <= 20:
            contador = contador + 1

    return contador

#mostrar_relatorio(notas)
def mostrar_relatorio(notas):
    media = calcular_media(notas)
    positivas = contar_positivas(notas)
    negativas = 10 - positivas
    bons = contar_bons(notas)
    excelentes = contar_excelentes(notas)

    print("\n----- RELATÓRIO DA TURMA -----")

    print("Lista das classificações:", notas)
    print(f"Média da turma: {media:.2f}")
    print("Maior classificação:", max(notas))
    print("Menor classificação:", min(notas))
    print("Número de classificações positivas:", positivas)
    print("Número de classificações negativas:", negativas)
    print("Número de alunos com Bom:", bons)
    print("Número de alunos com Excelente:", excelentes)

    print("\nTrabalho realizado por:", nome, "-", numero)
    print("\n Prima uma tecla para continuar...")
    s = msvcrt.getch()


#====



# 1. Definir as funções antes de serem chamadas no menu
def apresentar_classificacoes(lista_notas):
    print("\n--- Classificações ---")
    for indice, nota in enumerate(lista_notas, start=1):
        print(f"Aluno {indice}: {nota} valores")

def executar_matematica():
    print("\n--- Matemática ---")
    import math
    numero = float(input("Introduza um número: "))
    print(f"Raiz Quadrada: {math.sqrt}(numero:.2f)")
    print(f"Potência: {math.pow(numero, 2):.2f}")
    print(f"Valor de pi: {math.pi: .2f}")

# ===== Programa Principal
import random
import os
import msvcrt 

os.system("cls")



nome = input("Introduza o seu nome: ")
numero = input("Introduza o seu número de aluno: ")



# 2. Inicializar a lista e gerar as 10 notas
notas = []
for i in range(1, 11):
    nota = random.randint(1, 20)
    notas.append(nota)

# 3. Menu principal
opcao = ""
while opcao != "0":
    # os.system("cls")
    print("\n========= MENU PRINCIPAL =========")
    print("1 - Classificações")
    print("2 - Matemática")
    print("0 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        apresentar_classificacoes(notas)
    elif opcao == "2":
        executar_matematica()
    elif opcao == "0":
        print("Até a próxima!")
    else:
        print("Opção inválida.")

        #Igor Moura, Nº 12