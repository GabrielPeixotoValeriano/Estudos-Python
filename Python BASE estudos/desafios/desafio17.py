idade = int(input("Qual sua idade: "))

if idade > 19:
    print("Você é um adulto")
elif idade >=13 and idade <= 19:
    print("Você é um adolescente")
else:
    print("Você é uma criança")