#Mini desafio: Calcular quantos dias um produto duraria se a 
#pessoa usar X porções por dia

tamanho_produto = int(input("Qual o tamanho do produto? "))
tamanho_dose = float(input("Qual o tamanho da dose do produto? "))

duracao_produto = tamanho_produto / tamanho_dose

print(f"O produto de {tamanho_produto}mls sendo utilizado em porções de {tamanho_dose}mls vai durar {int(duracao_produto)} dias.")


print("Ola mundo Python")