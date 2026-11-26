import os
os.system("cls")




numeros = []

for i in range(5):
    numero = int(input(f"Introduza o {i + 1}.º número: "))
    numeros.append(numero)

print("Valores guardados no vetor")

for numero in numeros:
    print (numero)