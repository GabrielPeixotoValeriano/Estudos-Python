par_ou_impar = lambda x: 'par' if x % 2 == 0 else 'ímpar'

num1 = int(input("Digite o numero: "))

print(f"O valor escolhido pelo usuario é {num1} um valor {par_ou_impar(num1)}")
