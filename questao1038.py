
tabela = {
    1: 4.00,
    2: 4.50,
    3: 5.00,
    4: 2.00,
    5: 1.50
    }

escolha = input('').split()
cod, unid = int(escolha[0]), int(escolha[1])

preco = tabela[cod]*unid
print(f'Total: R$ {preco:.2f}')