import os
os.system("cls")
soma = 0

for dia in range(1, 8):
    temperatura = float(input(f"Temperatura do dia {dia}: "))
    soma = soma + temperatura

media = soma / 7

print("Soma das temperaturas:", soma)
print("Temperatura média:", media)