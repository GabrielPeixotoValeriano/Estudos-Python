num1 = 10
num2 = 10

print(num1 == num2)
# == O VALOR É IGUAL? Ele da false se um for int e outro string

print(num1 != num2)
# != O VALOR É DIFERENTE? 

print(num1 > num2)
#  > O VALOR É MAIOR QUE? 

print(num1 < num2)
# < O VALOR É MENOR QUE? 

print(num1 >= num2)
#  > O VALOR É MAIOR OU IGUAL QUE? 

print(num1 <= num2)
# < O VALOR É MENOR OU IGUAL QUE? 


idade = int(input("Qual é a sua idade? "))
cnh = True
verificador = idade >= 18 and cnh

# AND tem que ter as duas validações
# OR tem que ter pelo menos UMA das validaçoes
# NOT nega a condição, ou seja, inverte o valor lógico.
print(verificador)


