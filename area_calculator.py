import math
from math import pi

print('--------------------- \nCalculadora de área 📐 \n---------------------')

print('1. Triángulo \n2. Rectángulo \n3. Cuadrado \n4. Circulo \n5. Salir')

figura = int(input('\nSeleccione la figura: '))

if figura == 1 or figura == 2 or figura == 3:
    base = float(input('\nIngrese la base: '))
    altura = float(input('Ingrese la altura: '))
elif figura == 4:
    radio = float(input('\nIngrese el radio: '))


if figura == 1:
    area = (base * altura) / 2
    print('El area es = ', area)
elif figura == 2:
    area = base * altura
    print('El area es =', area)
elif figura == 3:
    area = altura**2
    print('El area es =', area)
elif figura == 4:
    area = pi*(radio**2)
    print('El area es =', area)



