num1 = 10
num2 = 5

print(num1 + num2)
print(num1 - num2)
print(num1 * num2)
print(num1 / num2)
print(num1// num2)
print(num1 % num2)
print(num1 ** num2)

preco = int(input("Digite o valor do produto:")) # valor em R$
desconto = int(input("Digite o desconto a ser aplicado: "))#Desconto em %
               
novo_preco = preco - (preco * desconto / 100)
print(f" 0 valor com desconto é de R$ {novo_preco}")