positivas = 0
for i in range (1, 9):
    nota = float(input("Nota do aluno: "))
    if nota >= 10:
        positivas = positivas + 1
        print("Número de classificações positivas:", positivas) 