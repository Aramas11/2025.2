import numpy
import math
from math import sqrt

# Índice de Massa Corporal (IMC);
peso = float(input("Peso: "))
altura = float(input("Altura: "))

imc = peso/(altura**2)

print("IMC: ", imc)

print("Muito abaixo do peso:", imc<17)
print("Abaixo do peso:", imc>=17 and imc<18.5)
print("Peso dentro do normal:", imc>=18.5 and imc<25)
print("Acima do peso normal:", imc>=25 and imc<30)
print("Muito acima do peso normal:", imc>=30)
