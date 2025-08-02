def fatorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fatorial (n - 1)
    
numberU = int(input("Digite o numero: "))

print(f" O fatorial de {numberU} é {fatorial(numberU)}")