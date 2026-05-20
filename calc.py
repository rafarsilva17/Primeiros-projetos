n1 = float(input("Digite o primeiro número: "))
operacao = input("Digite a operação (+, -, *, /): ")
n2 = float(input("Digite o segundo número: "))

if operacao ==  "+":
    print("Resultado", n1 + n2)

elif operacao == "-":
    print("Resultado", n1 - n2)

elif operacao == "*":
    print("Resultado", n1 * n2)

elif operacao == "/":
    print("Resultado", n1 / n2)

else:
    print("Operação inválida")    


