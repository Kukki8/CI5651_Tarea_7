import random

class Punto:
    def __init__(self, x, y):
        self.x = x
        self.y = y

def orientacion(p1, p2, r):
    prodCruz = (p2[1] - p1[1]) * (r[0] - p2[0]) - \
          (p2[0] - p1[0]) * (r[1] - p2[1])
    
    if prodCruz == 0: return 0
    
    # 1: Izquierda, -1: Derecha
    return 1 if prodCruz > 0 else -1

def distancia(p1, p2):
    return (p1[0] - p2[0])**2 + (p1[1] - p2[1])**2

def conseguirPivote(C):
    p = C[0]

    for punto in C[1:]:
        if punto[1] < p[1]:
            p = punto

        elif punto[1] == p[1] and punto[0] > p[0]:
            p = punto
    return p

def grahamScan(C):
    pList = list(C)
    m = len(pList)
    if m <= 2:
        return C
    
    p = conseguirPivote(pList)
    pList.remove(p)
    
    pList.sort(key=lambda punto: (orientacion(p, punto, (p[0] + 100, p[1])), distancia(p, punto)))
    
    ch = [] 
    ch.append(p)
    ch.append(pList[0]) 
    
    for i in range(1, m - 1):
        while len(ch) >= 2 and orientacion(ch[-2], ch[-1], pList[i]) <= 0:
            ch.pop()
        
        ch.append(pList[i])
        
    return set(ch)

def contarCapas(pList):
    pActual = set(pList)
    numCapas = 0
    
    while len(pActual) >= 3:
        ch = grahamScan(pActual)
        numCapas += 1
        pActual = pActual.difference(ch)
        
    return numCapas

# Ejemplo de prueba 1
P1 = [
    (0, 10), (5, 11), (10, 10), (12, 5), (10, 0), (5, -2), (0, -3), (-5, 0), (-8, 5), (-5, 9),
    (2, 7), (7, 6), (6, 2), (3, -1), (-3, 1), (-5, 7),
    (3, 4), (5, 3), (3, 2)
]

# Simulamos una entrada desordenada
random.shuffle(P1)
capas1 = contarCapas(P1)

print(f"Puntos de entrada: {P1}")
print(f"El número de capas convexas es: {capas1}")

# Ejemplo de prueba 2
P2 = [
    (0, 5), (5, 0), (0, -5), (-5, 0),  
    (1, 3), (3, 1), (1, -3), (-3, 1),  
    (0, 2), (2, 0), (0, -2),           
    (0, 0)                             
]

# Simulamos una entrada desordenada
random.shuffle(P2)
capas2 = contarCapas(P2)

print(f"Puntos de entrada: {P2}")
print(f"El número de capas convexas es: {capas2}")