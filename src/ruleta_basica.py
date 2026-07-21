"""
Ruleta de decisiones - versión básica (solo Python, sin librerías extra)
-----------------------------------------------------------------------
Pide opciones una a una. Cuando termines, pulsa Enter en blanco
(o escribe "fin") y sortea una ganadora.

Ejecutar:  python ruleta_basica.py
"""

import random
import time


# AJUSTES  (cambia estos números y ejecuta otra vez para ver qué pasa)

SEGUNDOS = 3.0   # cuánto dura la carga
PASOS = 40       # en cuántos trocitos se divide esa carga


# 1. PEDIR LAS OPCIONES

print()
print("=" * 40)
print("       RULETA DE DECISIONES")
print("=" * 40)
print("Escribe una opción y pulsa Enter.")
print("Para terminar: Enter en blanco o escribe 'fin'.")
print()

opciones = []

while True:
    numero = len(opciones) + 1
    entrada = input("  " + str(numero) + ". ")
    entrada = entrada.strip()

    if entrada == "" or entrada.lower() == "fin":
        break

    if entrada in opciones:
        print("     Esa ya estaba.")
        continue

    opciones.append(entrada)


# 2. COMPROBAR QUE HAY OPCIONES SUFICIENTES

if len(opciones) == 0:
    print()
    print("No has escrito ninguna opción.")

elif len(opciones) == 1:
    print()
    print("Solo hay una opción: " + opciones[0])

else:
    print()
    print(str(len(opciones)) + " opciones en juego.")
    print()

    # 3. ELEGIR LA GANADORA
    # Esta es la línea que decide de verdad. Todo lo demás es presentación.
    ganadora = random.choice(opciones)

    # 4. BARRA DE CARGA
    # Si dura 3 segundos partidos en 40 pasos,
    # cada paso espera 3/40 = 0.075 segundos.
    espera_por_paso = SEGUNDOS / PASOS

    print("Girando la ruleta...")
    print("[", end="", flush=True)

    for paso in range(PASOS):
        time.sleep(espera_por_paso)
        print("#", end="", flush=True)

    print("]")

    # 5. ENSEÑAR LA GANADORA
    print()
    print("+" + "-" * 38 + "+")
    print("|" + "LA GANADORA ES".center(38) + "|")
    print("|" + ganadora.upper().center(38) + "|")
    print("+" + "-" * 38 + "+")
    print()
