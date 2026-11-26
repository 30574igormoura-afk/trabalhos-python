notas = []
for i in range(5):
    nota = float(input(f"Insira a nota {i+1}: "))
    notas.append(nota)

maior = notas[0]
for n in notas:
    if n > maior:
        maior = n
positivas = 0
negativas = 0
for nota in notas:
    if nota >= 10:
        positivas += 1
    else:
        negativas += 1

print(f"A maior nota é: {maior}")
print(f"Notas positivas: {positivas}")
print(f"Notas negativas: {negativas}")