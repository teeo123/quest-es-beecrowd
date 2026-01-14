number = input('').split()

a,b,c = int(number[0]), int(number[1]), int(number[2])

maiorab = (a+b+abs(a-b))//2

maior = (maiorab + c + abs(maiorab - c)) // 2

print(maior, 'eh o maior')