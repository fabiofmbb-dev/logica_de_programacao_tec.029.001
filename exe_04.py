nomes = []

while True:
    nome = input("Nome: ")
    if nome == "":
     break
    nomes.append(nome)

nomes.sort()
print (nomes)
