#numero = int(input("digite um numero: "))

#if numero == 10:
    #print("Acertou o numero")
#else:
    #print("Você errou o numero")

#idade = int(input("Qual sua idade? "))

#if idade >= 18:
    #print("Você é maior de idade")
#else:
    #print("você é menor de idade")

nota1 = float(input("Digite sua a1: "))
nota2 = float(input("Digite sua a2: "))

media = (nota1 + nota2)/ 2

print(media)

if media >= 6:
    print("Aprovado")
elif media >= 2 or media <= 6:
    print("Recuperação")
else:
    print("Reprovado")