import os
os. system("cls") # limpar ecrã

# Ler 3  números e determinar qual é maior
num1 = int(input("Introduza o primeiro número"))
num2 = int(input("Introduza o segundo número"))
num3 = int(input("Introduza o terceiro número"))

maior = num1

if num2 > maior:
    maior = num2

if num3 > maior:
    maior = num3
print(f"o maior número é: {maior}")
