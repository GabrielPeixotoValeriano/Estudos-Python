def dobro (num):
    return num * 2

def quadrado (num):
    return dobro(num) ** 2

numberU = int(input("digite o numero: "))

print(f"O dobro de {numberU} é {dobro(numberU)} e esse numero elevado ao quadrado é {quadrado(numberU)}")