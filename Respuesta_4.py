import math

class Punto:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Evento:
    def __init__(self, f, n):
        self.f = f
        self.n = n

def distanciaCuadrada(p1, p2):
    return (p1.x - p2.x)**2 + (p1.y - p2.y)**2

def calcularAngulos(p1, p2, R):

    distC = distanciaCuadrada(p1, p2)
    distancia = math.sqrt(distC)
    
    if distancia > 2 * R:
        return None
    
    anguloCentral = math.atan2(p2.y - p1.y, p2.x- p1.x)

    cosApertura = distancia / (2 * R)

    if cosApertura > 1:
        anguloApertura = 0.0
    else:
        anguloApertura = math.acos(cosApertura)
        
    return anguloCentral, anguloApertura, distancia

def coberturaMaxima(P, R):

    n = len(P)
    if n == 0:
        return 0, (0.0, 0.0)
    
    maxCobertura = 1 
    centroOptimo = (P[0].x, P[0].y)

    for i in range(n):
        coberturaActual = 0
        for j in range(n):
            if distanciaCuadrada(P[i], P[j]) <= R * R:
                coberturaActual += 1

        if coberturaActual > maxCobertura:
            maxCobertura = coberturaActual
            centroOptimo = (P[i].x, P[i].y) 

    for i in range(n):
        p1 = P[i]
        eventos: list[Evento] = []
        
        for j in range(n):
            if i == j: continue

            resultado = calcularAngulos(p1, P[j], R)
            if resultado is None:
                continue
                
            anguloCentral, anguloApertura, d = resultado
            
            anguloInicio = anguloCentral - anguloApertura
            anguloFin = anguloCentral + anguloApertura

            eventos.append(Evento(anguloInicio, 1))
            eventos.append(Evento(anguloFin, -1))

            if anguloInicio < -math.pi:
                eventos.append(Evento(anguloInicio + 2 * math.pi, 1))

            if anguloFin > math.pi:
                eventos.append(Evento(anguloFin - 2 * math.pi, -1))
        
        if not eventos:
            continue

        eventos.sort(key=lambda x: (x.f, -x.n))
    
        coberturaActual = 1
        
        for evento in eventos:
            coberturaActual += evento.n

            if coberturaActual > maxCobertura:
                maxCobertura = coberturaActual
                
                anguloOptimo = evento.f
            
                centroOptimo = (
                    p1.x + R * math.cos(anguloOptimo),
                    p1.y + R * math.sin(anguloOptimo)
                )

    return maxCobertura, centroOptimo


# Ejemplo de la tarea
P1 = [
    (0.5, 1.9),
    (1.2, 3.0),
    (2.2, 1.2),
    (3.4, 2.3), 
    (3.8, 1.2),
    (3.0, 1.5)
]

p1Puntos = [Punto(x, y) for x, y in P1]

radio = 1.0

maxCobert, centroOpt = coberturaMaxima(p1Puntos, radio)

print("\n--- Resultado de Prueba 1 ---")
print(f"El radio R es: {radio}")
print(f"La cobertura máxima es: {maxCobert}")
print(f"La ubicación del centro óptimo es: {centroOpt}")


# Ejemplo 2
P2 = [
    (0.0, 0.0),
    (4.0, 0.0),
    (2.0, 3.0),
    (2.0, -3.0)
]

radio2 = 1.1

p2Puntos = [Punto(x, y) for x, y in P2]

maxCobert2, centroOpt2 = coberturaMaxima(p2Puntos, radio2)

print("\n--- Resultado de Prueba 2 ---")
print(f"El radio R es: {radio2}")
print(f"La cobertura máxima es: {maxCobert2}")
print(f"La ubicación del centro óptimo es: {centroOpt2}")


# Ejemplo 3
P3 = [
    (2.2, 1.2), 
    (3.4, 2.3), 
    (3.8, 1.2), 
    (3.0, 1.5), 
    (2.0, 2.5), 
    (3.0, 3.5)
]

radio3 = 1.0

p3Puntos = [Punto(x, y) for x, y in P3]

maxCobert3, centroOpt3 = coberturaMaxima(p3Puntos, radio3)

print("\n--- Resultado de Prueba 3 ---")
print(f"El radio R es: {radio3}")
print(f"La cobertura máxima es: {maxCobert3}")
print(f"La ubicación del centro óptimo es: {centroOpt3}")