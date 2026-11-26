from random import randint

numero = randint(1, 20)

print("Número gerado:", numero) 
import os
os.system("cls")  # Limpar o ecrã

# Lista para guardar as notas
notas = []

# Função para calcular a média
def calcular_media(notas):
    return sum(notas) / len(notas)


# Função para contar as positivas
def contar_positivas(notas):
    contador = 0
    for nota in notas:
        if nota >= 10:
            contador += 1
    return contador


# Função para contar os Bons
def contar_bons(notas):
    contador = 0
    for nota in notas:
        if nota >= 14 and nota <= 17:
            contador += 1
    return contador


# Função para contar os Excelentes
def contar_excelentes(notas):
    contador = 0
    for nota in notas:
        if nota >= 18 and nota <= 20:
            contador += 1
    return contador


# Função para mostrar o relatório
def mostrar_relatorio(notas):
    media = calcular_media(notas)
    positivas = contar_positivas(notas)
    negativas = len(notas) - positivas
    bons = contar_bons(notas)
    excelentes = contar_excelentes(notas)

    maior = max(notas)
    menor = min(notas)

    print("\n------ RELATÓRIO DA TURMA ------")

    print("Classificações:", notas)
    print(f"A média da turma é: {media:.2f}")
    print("A maior classificação é:", maior)
    print("A menor classificação é:", menor)
    print("Número de positivas:", positivas)
    print("Número de negativas:", negativas)
    print("Número de alunos com Bom:", bons)
    print("Número de alunos com Excelente:", excelentes)

    print("--------------------------------")
    print("Trabalho realizado por: [O teu nome]")
    print("Número de aluno: [O teu número]")


# PROGRAMA PRINCIPAL

for i in range(1, 11):
    nota = float(input(f"Introduza a classificação do aluno {i}: "))
    notas.append(nota)

# Mostrar o relatório final
mostrar_relatorio(notas)

 # Igor Moura, Nº 12