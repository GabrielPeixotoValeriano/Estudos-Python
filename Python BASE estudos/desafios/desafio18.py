carros = ["BMW x6", "BMW i5", "BMW i8"]


selecao = input("Selecione o seu carro: ")

if selecao in carros:
    print("Carro disponivel")
else:
    print("Carro indisponivel")