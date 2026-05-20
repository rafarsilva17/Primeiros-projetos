V = float(input( "Digite o valor do produto: "))
P = float(input( "Digite a porcentagem do desconto: "))
Desconto = round((V*P)/100.2)
Valor_final = round(V-Desconto, 2)

print(" Valor do produto: ", V)
print(" Porcentagem do Desconto: ", P)
print(" Desconto: ", Desconto)
print(" Valor final: ", Valor_final)