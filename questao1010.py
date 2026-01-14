A = input('').split()
B = input('').split()


a, b, c = int(A[0]), int(A[1]), float(A[2])
aa, bb, cc = int(B[0]), int(B[1]), float(B[2])

total = ( b*c) + ( bb*cc )

print(f'VALOR A PAGAR: R$ {total:.2f}')