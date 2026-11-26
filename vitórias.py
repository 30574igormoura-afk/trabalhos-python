print("Hollow Knight")
jogos=int(input("Número de jogos: "))
vitorias=int(input("Número de vitórias: "))

if jogos > vitorias / 2:
    print("Muito bom, campanha positiva")
elif jogos < vitorias /2:
    print("Que pena, campanha negativa")