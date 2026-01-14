n = input('').split()

n1,n2,n3,n4 = float(n[0]), float(n[1]), float(n[2]), float(n[3])

media = ((n1 * 2) + (n2*3) + (n3*4) + (n4*1))/10

if media >= 5 and media <=6.9:
    print(f'Media: {media:.1f}')
    print('Aluno em exame.')
    nova_n = float(input(''))
    print('Nota do exame:',nova_n )
    media2 = (nova_n + media)/2
    if media2 >= 5:
        print('Aluno aprovado.')
        print(f'Media final: {media2:.1f}')
    else:
        print('Aluno reprovado.')
        print(f'Media final: {media2:.1f}')

elif media >= 7:
    print(f'Media: {media:.1f}')
    print('Aluno aprovado.')

else: 
    print(f'Media: {media:.1f}')
    print('Aluno reprovado')