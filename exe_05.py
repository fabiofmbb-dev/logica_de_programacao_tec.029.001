import os
usuarios = []
while True:
    os.system("cls")
    nome = input("Nome: ")
    if nome == "":
        break
    idade = input("Idade ")
    email = input("E-mail: ")
    cpf = input("CPF")
    telefone = input("Telefone: ")
    usuarios.append([nome, idade, email, cpf, telefone])
    os.system("cls")
    print(usuarios)
   
