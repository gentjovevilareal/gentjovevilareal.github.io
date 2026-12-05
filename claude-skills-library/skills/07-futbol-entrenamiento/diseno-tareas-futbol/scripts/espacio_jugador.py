#!/usr/bin/env python3
"""Calcula el área individual de juego (m²/jugador) de una tarea de fútbol.

Uso: python3 espacio_jugador.py LARGO ANCHO JUGADORES_CAMPO [--porteros N] [--comodines N] [--contar-comodines]

Por defecto, el cálculo usa solo jugadores de campo de los equipos (sin porteros ni
comodines), que es la convención más frecuente en la literatura sobre juegos reducidos.
Las categorías orientativas no son umbrales científicos exactos.
"""
import argparse

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("largo", type=float, help="Largo del espacio (m)")
p.add_argument("ancho", type=float, help="Ancho del espacio (m)")
p.add_argument("jugadores", type=int, help="Total de jugadores de campo de ambos equipos")
p.add_argument("--porteros", type=int, default=0)
p.add_argument("--comodines", type=int, default=0)
p.add_argument("--contar-comodines", action="store_true", help="Incluir comodines en el denominador")
a = p.parse_args()

area = a.largo * a.ancho
n = a.jugadores + (a.comodines if a.contar_comodines else 0)
api = area / n if n else float("nan")
if api < 75:
    cat = "muy reducido: muchas acciones técnicas, duelos, aceleraciones; poca carrera a alta velocidad"
elif api < 150:
    cat = "reducido-medio: intermitente de alta intensidad"
elif api < 250:
    cat = "amplio: más distancia a alta velocidad"
else:
    cat = "muy amplio: aproximación a demandas de carrera de partido (≈ 300+ m²/jugador en el partido)"
print(f"Área total: {area:.0f} m²")
print(f"Jugadores en el cálculo: {n} (porteros {a.porteros}, comodines {a.comodines}{' incluidos' if a.contar_comodines else ' excluidos'})")
print(f"Área individual de juego: {api:.0f} m²/jugador")
print(f"Orientación: {cat}")
print("Para un objetivo de m²/jugador, dimensiones posibles (ratio largo:ancho 1,5:1):")
for objetivo in (50, 100, 150, 200, 300):
    a_tot = objetivo * n
    ancho = (a_tot / 1.5) ** 0.5
    print(f"  {objetivo:>3} m²/jug -> {ancho*1.5:.0f} × {ancho:.0f} m")
