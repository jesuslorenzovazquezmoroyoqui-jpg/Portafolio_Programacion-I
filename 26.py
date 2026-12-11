def atacar(damage, arma = "Machete"):
    print(arma, damage)

    atacar(50, arma = "AMLO")
    atacar(arma="irma", damage=900)
    atacar(30)

def min_mas(lista):
    return min(lista), max(lista)

    menor, mayor = min_mas[(4, 9, 12)] [0]

vida = 100
def golpe():
    vida = 50

def golpe():
    print(vida)

def golpe2():
    global vida
    vida = 50

golpe2()
print(vida)

puntos = 0
def sumar():
    global puntos
    puntos += 10


def recompensa(nivel, bono = 0, mult = 1):
    total = nivel * 100 + bono
    return total * mult

print(recompensa(2))
print(recompensa(2, 50))
print(recompensa(2, mult=2))
print(recompensa(3, 10, 2))

def curar(vida, bonus = 10):
    return vida + bonus
print(curar(50))
print(curar(50, 25))

Equis = 10

def cambia():
    m = 20
    return m

print(cambia())
print(Equis)



def sumar():
    puntos = 0
    puntos += 10
    return puntos

sumar()

