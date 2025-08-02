#Listas, Tuplas, Dicionarios

#Dicionarios para representar e organizar dados como pares de chave-valor

usuario = {
    "nome": "Gabriel",
    "idade": 23,
    "departamento": "TI"
}

usuario["idade"] = 24
usuario["cidade"] = "São Paulo"

print(usuario)
print(usuario["nome"])



aluno = {
    "name": input("Nome do Aluno: "),
    "year": input("Idade do Aluno: "),
    "nota": input("Nota do Aluno: ")
}

print(f"{aluno["name"]} tem {aluno["year"]} anos de idade e tirou uma nota de {aluno["nota"]}")