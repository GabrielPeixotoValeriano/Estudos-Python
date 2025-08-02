def potencia (base, expoente=2):
    return base ** expoente

baseU = int(input("Digite o valor da base: "))
expoenteU = (input("Digite o valor do expoente: (valor padrão é 2) "))

if expoenteU : 
    print(f"O resultado é: {potencia(baseU, int(expoenteU))}")
else:
    print(f"O resultado é: {potencia(baseU)}")

