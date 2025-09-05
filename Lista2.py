jugadores = ["eric", "john", "michael", "toby", "james"]

#lista de puntos

puntajes = [100, 200, 300, 400, 500]

#mostrar todos los jugadores y sus puntajes
print("resultados de la primera ronda")
for i in range(len(jugadores)):
    print(f"{jugadores[i]}: obtuvo {puntajes[i]} puntos")
    
#ordenar jugadores por puntajes de mayor a menor
jugadores_ordenados = [x for _, x in sorted(zip(puntajes, jugadores), reverse=True)]
puntajes_ordenados = sorted(puntajes, reverse=True)
print("\nResultados ordenados de la primera ronda")


