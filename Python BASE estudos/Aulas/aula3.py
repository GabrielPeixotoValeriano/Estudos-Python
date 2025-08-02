nome = input("Digite seu nome: ")
idade_form = int(input("Digite sua idade: "))
anos_futuro = int(input("Digite daqui quantos anos você deseja calcular: "))

#Com o f-string
print(f"Olá {nome}, você tem {idade_form} anos de idade.")
#Sem o f-string AQUI VAI DAR ERRO
#print ("Olá " + nome + ". Você tem " + idade_form + " anos de idade")

print(f"Olá {nome}, você tem {idade_form} anos de idade. Daqui {anos_futuro} anos você tera: {idade_form + anos_futuro}")