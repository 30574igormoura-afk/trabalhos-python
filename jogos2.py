# Ler dados
print("Minecraft")
jogos = int(input("Introduza o número total de jogos: "))
vitorias = int(input("Introduza o número de vitórias: "))
empates = int(input("Introduza o número de empates: "))

# Cálculos dos pontos
pontos_possiveis = jogos * 3
pontos_obtidos = (vitorias * 3) + (empates * 1)


print(f"\nPontos Possíveis: {pontos_possiveis}")
print(f"Pontos Obtidos: {pontos_obtidos}")


if pontos_obtidos >= (pontos_possiveis / 2):
    print("Resultado: Campanha Positiva")
else:
    print("Resultado: Campanha Negativa")