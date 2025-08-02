altura = float(input('Qual é a sua Altura em cm:'))

peso = float(input('Qual é o seu peso em kg:'))

imc = peso / (altura/100)**2

print(imc)

if imc < 18.5:
    print("magreza")

elif imc >= 18.5 and imc <24.9:
    print("normal")

elif imc >= 25.0 and imc <29.9:
    print("sobrepeso")

elif imc >= 30.0 and imc <39.9:
    print("obesidade")

else:
    print("obesidade grave")