#Listas, Tuplas, Dicionarios

#Lista usado em vários itens mutáveis
frutas = ["Abacaxi", "Morango", "Laranja", "Banana"]
print(len(frutas))
print(frutas)

frutas.append("Uva")
print(len(frutas))
print(frutas)

frutas.append("Laranja")
print(len(frutas))
print(frutas)

frutas.remove("Banana")
print(len(frutas))
print(frutas)

tarefas = []

tarefas.append("Estudar Python")
tarefas.append("Estudar Django")
tarefas.append("Estudar Angular")
tarefas.append("Fazer o almoço")
tarefas.append("Lavar a louça")

print("Minhas tarefas diárias: ")
for tarefa in tarefas:
    print(f"Tarefa: {tarefa}")