def CalcularRetangulo(comprimento, largura):
    area = comprimento * largura
    perimetro = 2 * (comprimento + largura)
    return area, perimetro


# Programa principal
comprimento = float(input("Introduza o comprimento do retângulo: "))
largura = float(input("Introduza a largura do retângulo: "))

area, perimetro = CalcularRetangulo(comprimento, largura)

print("Área do retângulo:", area)
print("Perímetro do retângulo:", perimetro)
#Martim pinto