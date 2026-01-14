contador_positivos = 0

for _ in range (6):
    numero = float(input(''))
    if numero > 0:
        contador_positivos +=1


print(f'{contador_positivos} valores positivos')
