import os
os.system("cls")

import random
numero=random.randint(0,100)
valor_utilizador= int(input("introduza um numero de 0 a 100"))

tentativas = 1
while valor_utilizador != numero:
    if valor_utilizador < numero:
        print("O número é maior")
    else: 
        print("O número é menor")

    print(f"Tentativa {tentativas}: {valor_utilizador} não é o número sorteado")
    tentativas += 1
    valor_utilizador = int(input("Tente novamente: "))

print(f"Acertou !!! Número sorteado: {numero}")
