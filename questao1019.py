total_segundos = int(input(''))


horas = total_segundos // 3600
resto = total_segundos % 3600
minutos = resto // 60
segundos = resto % 60
 
print(f'{horas}:{minutos}:{segundos}')