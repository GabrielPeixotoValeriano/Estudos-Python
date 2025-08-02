capital = {
    "Brasil" : "Brasília",
    "Argentina":'Buenos Aires',
    "Chile":"Santiago",
    "Australia":"Canberra",
    "Canada":"Ottawa"
}

escolha = input("Escolha seu país")

if escolha in capital:
    print(capital[escolha])
else:
    print("País não esta na lista")