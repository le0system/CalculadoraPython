num1 = input("Digite o primeiro número: ")
num2 = input("Digite o segundo número: ")

operador = input("Digite o operador desejedao ( + , - , * , / ): ")

match operador:
    case "+":
        soma =float(num1) + float(num2)
        print(f"{num1} + {num2} = {soma}")
    case "-":
        sub =float(num1) - float(num2)
        print(f"{num1} - {num2} = {sub}")
    case "*":
        mult =float(num1) * float(num2)
        print(f"{num1} * {num2} = {mult}")
    case "/":
        if float(num2) == 0:
            print("Erro: Divisão por zero não é permitida.")
        else:
            div =float(num1) / float(num2)
            print(f"{num1} / {num2} = {div}")
    case _:
        print("Operador inválido")

print("Fim do programa, obrigado por usar a calculadora")

