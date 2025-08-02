def apenas_numeros(cpf_entrada):
    return cpf_entrada.isdigit()

def tem_11_digitos(cpf_entrada):
    return len(cpf_entrada) == 11

def digitos_iguais(cpf_entrada):
    return cpf_entrada == cpf_entrada[0] * 11

def calcular_primeiro_digito(cpf_entrada):
    soma = 0
    for i in range(9):
        digito = int(cpf_entrada[i])
        fatorial = 10 - i
        soma += digito * fatorial
    verificador1 = (soma * 10) % 11
    return 0 if verificador1 >= 10 else verificador1

def calcular_segundo_digito(cpf_entrada, verificador1):
    soma2 = 0
    for i in range(10):
        digito = int(cpf_entrada[i]) if i < 9 else verificador1
        fatorial = 11 - i
        soma2 += digito * fatorial
    verificador2 = (soma2 * 10) % 11
    return 0 if verificador2 >= 10 else verificador2

def validar_cpf(cpf_entrada):
    if not apenas_numeros(cpf_entrada):
        print("❌ Erro: CPF deve conter apenas números.")
        return
    
    elif not tem_11_digitos(cpf_entrada):
        print("❌ Erro: CPF deve conter exatamente 11 dígitos.")
        return

    elif digitos_iguais(cpf_entrada):
        print("❌ Erro: CPF inválido — todos os dígitos são iguais.")
        return

    print(f"Seu CPF é: {cpf_entrada}")

    verificador1 = calcular_primeiro_digito(cpf_entrada)
    print(f"Primeiro dígito verificador calculado: {verificador1}")
    print(f"Dígito informado no CPF: {cpf_entrada[9]}")

    if verificador1 != int(cpf_entrada[9]):
        print("❌ Primeiro dígito INCORRETO. CPF inválido.")
        return
    else:
        print("✅ Primeiro dígito CORRETO!")

    verificador2 = calcular_segundo_digito(cpf_entrada, verificador1)
    print(f"Segundo dígito verificador calculado: {verificador2}")
    print(f"Dígito informado no CPF: {cpf_entrada[10]}")

    if verificador2 == int(cpf_entrada[10]):
        print("✅ Segundo dígito CORRETO!")
        print("✅ CPF VÁLIDO!")
    else:
        print("❌ Segundo dígito INCORRETO. CPF inválido.")



cpf_entrada = input("Digite seu CPF (somente números): ")
validar_cpf(cpf_entrada)