import math
numeros = input('').split()
a,b,c = float(numeros[0]), float(numeros[1]), float(numeros[2])

delta = (b**2)-4*a*c


if delta < 0 or a == 0:
    print('Impossivel calcular')
    

else:
    bask = (-(b) + math.sqrt(delta))/(2*a)
    bask2 = (-(b) - math.sqrt(delta))/(2*a)
    print(f'R1 = {bask:.5f}')
    print(F'R2 = {bask2:.5f}')