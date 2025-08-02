
cpf_entrada = input("Digite seu CPF (somente números): ")


if not cpf_entrada.isdigit():
    print("❌ Erro: CPF deve conter apenas números.")

elif len(cpf_entrada) != 11:
    print("❌ Erro: CPF deve conter exatamente 11 dígitos.")

elif cpf_entrada == cpf_entrada[0] * 11:
    print("❌ Erro: CPF inválido — todos os dígitos são iguais.")

else:
    print(f"Seu CPF é: {cpf_entrada}")

    soma = 0
    for i in range(9):
        digito = int(cpf_entrada[i])
        peso = 10 - i
        soma += digito * peso
        print(f"{digito} x {peso} = {digito * peso}")

    verificador1 = (soma * 10) % 11
    if verificador1 == 10:
        verificador1 = 0

    print(f"Primeiro dígito verificador calculado: {verificador1}")
    print(f"Dígito informado no CPF: {cpf_entrada[9]}")

    if verificador1 != int(cpf_entrada[9]):
        print("❌ Primeiro dígito INCORRETO. CPF inválido.")
    else:
        print("✅ Primeiro dígito CORRETO!")

        soma2 = 0
        for i in range(10):
            digito = int(cpf_entrada[i]) if i < 9 else verificador1
            peso = 11 - i
            soma2 += digito * peso
            print(f"{digito} x {peso} = {digito * peso}")

        verificador2 = (soma2 * 10) % 11
        if verificador2 == 10:
            verificador2 = 0

        print(f"Segundo dígito verificador calculado: {verificador2}")
        print(f"Dígito informado no CPF: {cpf_entrada[10]}")

        if verificador2 == int(cpf_entrada[10]):
            print("✅ Segundo dígito CORRETO!")
            print("✅ CPF VÁLIDO!")
        else:
            print("❌ Segundo dígito INCORRETO. CPF inválido.")
