
distancia = float(input("Distância percorrida (km): "))

if distancia < 0:
    print("Distância inválida.")
elif distancia <= 5:
    preco = 5
elif distancia <= 15:
    preco = 5 + (distancia - 5) * 0.80
else:
    preco = 13 + (distancia - 15) * 0.60

if distancia >= 0:
    print(f"Preço da viagem: {preco:.2f} €")