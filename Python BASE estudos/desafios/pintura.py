import math


rendimento = int(input("Digite o rendimento da tinta em m2: "))

altura = int(input("Digite o altura da parede em metros: "))

largura = int(input("Digite o largura da parede em metros: "))



def latas ():
    area = altura * largura
    total =math.ceil(area/rendimento)
    print(f"Você precisará de {total} lata(s) de tinta.")

latas()

