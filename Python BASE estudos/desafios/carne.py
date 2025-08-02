temperatura = int(input("Qual a temperatura da carne? "))

if temperatura < 48:
    print("Deixe cozinha mais")

elif temperatura in range(48, 55):
    print("Selada")

elif temperatura in range(55, 60):
    print("Ao ponto para o mal passado")

elif temperatura in range(60, 65):
    print("Ao ponto")

elif temperatura in range(65, 71):
    print("Ao ponto para o bem passado")

elif temperatura in range(71, 80):
    print("Bem passado")

else:
    print("Queimou, chefe, pode jogar fora")