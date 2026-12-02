X = float(input("Informe o valor de x: ").replace(',','.'))
Y = float(input("Informe o valor de y: ").replace(',','.'))

# menu
Print("1 - Soma")
Print("2 - Subtração")
Print("3 - Multiplicação")
Print("4 - Dvisisão")
opcao = input("Opção desejada: ").strip()

match opcao: 
    case "1":
        print(f"A soma dos números é {x+y}")
    case "2":
        print(f"A subtração dos números é {x-y}")
    case "3":
        print(f"A multiplicação dos números é {x*y}")
    case "4":
        print(f" A dvisião dos números é {x/Y}")
    case _:
        print("opção inválida")
