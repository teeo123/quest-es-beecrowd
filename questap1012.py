valor = input('').split()
pi = 3.14159

a,b,c = float(valor[0]) , float(valor[1]), float(valor[2])

tr = (a*c)/2

print(f'TRIANGULO: {tr:.3f}')

ra = pi *(c*c)

print(f'CIRCULO: {ra:.3f}')

trape = (a + b) * (c/2)

print(f'TRAPEZIO {trape:.3f}')

quadra = b*b
print(f'QUADRADO: {quadra:.3f}')

retan = a*b
print(f'RETANGULO: {retan:.3f}')