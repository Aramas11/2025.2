import numpy
import math
from math import sqrt

# Print Hello World
print('Hello World')

# Declaração de Variáveis
varString = "Andre Felipe"
print(varString)

varInt = 1
print(varInt)
print(type(varInt))

varFloat = 1.2
print(varFloat)
print(type(varFloat))

varBool = True
print(varBool)
print(type(varBool))

# Importando módulos
print(math.sqrt(25))
print(sqrt(25))

# Atribuição e Aritmétricos
resultadoSoma = 5+5 # Atribuição
print(resultadoSoma)

print(5+5)  # Soma
print(2-5)  # Subtração
print(2*5)  # Multiplicação
print(10/2) # Divisão
print(2**10) # Exponencial
print(10//9) # Parte inteira da divisão
print(11%10) # Resto da divisão

# Operadores Compostos
x = 9
y = 9
z = 9
w = 9
v = 9
x += 1
y -= 1
z *= 1
w /= 1
v %= 1
print(x, y, z, w, v)

a, b, c = 2, 4, 8
a, b, c = a*2, a+b+c, a*b*c
print(a, b, c)
(x2,y2) = (1,2)
print(x2, y2)

# Operadores Lógicos
varLogica1= True
varLogica2 = False

print("Valor de 'not varLogica': ", not varLogica1)     # Not
print("Valor de 'varLogica1 e var Logica2': ", varLogica1 and varLogica2)   #And
print("Valor de 'varLogica1 e var Logica2': ", varLogica1 or varLogica2)   #Or

# Expressões Lógicas
print(2==2)
print(2!=2)
print(2>2)
print(2>=2)
print(2<2)
print(2<=2)

# Entradas e Saídas
login = input("Login:")
senha = input("Senha:")

print("O usuário informado foi: %s, e a senha digitada foi: %s" %(login, senha))