amigo1 = {"Marcos", "Ana", "Sophia", "Arthur", "Amanda"}

amigo2 = {"Jose", "Arthur", "Ana", "Pedro", "Jorge"}


result = amigo1.intersection(amigo2) #aparecem nos dois
result2 = amigo1.union(amigo2) #só deixa aparecer uma vez
result3 = amigo1.difference(amigo2) #mostra os que estão na lista 1 e não estão na lista 2

print(result)
print(result2)
print(result3)
