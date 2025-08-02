from aula9funcoes import saudacao, somar, calcular_desconto

saudacao("Gabriel", 23)
saudacao("Andre", 47)

print(somar(2,10))

valor_final = calcular_desconto(100, 20)
print(f"O valor final com desconto é de R${valor_final:.2f}")