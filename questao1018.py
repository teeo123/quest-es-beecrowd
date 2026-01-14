valor = int(input(''))
cedulas = [100, 50, 20, 10, 5, 2, 1]

print(valor)  # Mostra o valor inicial

for cedula in cedulas:
    quantidade = valor // cedula
    # Pega quantas vezes a cédula cabe no valor
    valor = valor % cedula
    # Atualiza o valor para o que sobrou
    print(f'{quantidade} nota(s) de R$ {cedula},00')

