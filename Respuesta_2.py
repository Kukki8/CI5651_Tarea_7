def KMPPre(x):
    n = len(x)
    b = [0] * (n + 1)
    j = -1
    b[0] = j
    
    for i in range(1, n + 1):
        while j >= 0 and x[i - 1] != x[j]:
            j = b[j]  
        
        j += 1
        b[i] = j
        
    return b

def subcadenaMasGrande(S):

    n = len(S)
    if n == 0:
        return ""
    
    b = KMPPre(S)
    longT = b[n]
    
    return S[:longT]

# Ejemplos de prueba
cadena1 = "ABRACADABRA"
resultado1 = subcadenaMasGrande(cadena1)

cadena2 = "AREPERA"
resultado2 = subcadenaMasGrande(cadena2)

cadena3 = "ALGORITMO"
resultado3 = subcadenaMasGrande(cadena3)

cadena4 = "AAAAAAAAA"
resultado4 = subcadenaMasGrande(cadena4)

cadena5 = "ABCDEFGH"
resultado5 = subcadenaMasGrande(cadena5)

print(f"Para la cadena {cadena1}, la respuesta sería: '{resultado1}'")
print(f"Para la cadena {cadena2}, la respuesta sería: '{resultado2}'")
print(f"Para la cadena {cadena3}, la respuesta sería: '{resultado3}'")
print(f"Para la cadena {cadena4}, la respuesta sería: '{resultado4}'")
print(f"Para la cadena {cadena5}, la respuesta sería: '{resultado5}'")