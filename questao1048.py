
salario_atual = float(input())

if salario_atual <= 400.00:
    percentual = 15
elif salario_atual <= 800.00:
    percentual = 12
elif salario_atual <= 1200.00:
    percentual = 10
elif salario_atual <= 2000.00:
    percentual = 7
else:  
    percentual = 4


reajuste_ganho = salario_atual * (percentual / 100.0)
novo_salario = salario_atual + reajuste_ganho
print(f"Novo salario: {novo_salario:.2f}")
print(f"Reajuste ganho: {reajuste_ganho:.2f}")
print(f"Em percentual: {percentual} %")