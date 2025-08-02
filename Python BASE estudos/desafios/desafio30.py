# def multiplicar (num1, num2):
#   return num1 * num2


multiplicar = lambda x, y : x * y

num1 = int(input("Digite o primeiro numero: "))
num2 = int(input("Digite o segundo numero: "))

print(f"A multiplicação de {num1} e {num2} é de {multiplicar(num1, num2)}")