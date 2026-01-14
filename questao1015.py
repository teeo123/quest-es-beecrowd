import math 
n1 = input('').split()
n2 = input('').split()

x1,y1 = float(n1[0]), float(n1[1])
x2,y2 = float(n2[0]), float(n2[1])

calculo = (x2 - x1)**2 + (y2-y1)**2

raiz = math.sqrt(calculo)
print(f'{raiz:.4f}')