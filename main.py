#!/usr/bin/env python3
"""
PROGRAMA PRINCIPAL AUTÓNOMO: EL ÚLTIMO HALLOWEEN.
Autor/a: [Tu Nombre]
Grupo: 1º DAW

Ejecuta directamente este fichero para jugar tu aventura en consola estándar:
    python3 main.py
"""

import sys
import os

DIRECTORIO_RAIZ = os.path.dirname(os.path.abspath(__file__))
if DIRECTORIO_RAIZ not in sys.path:
    sys.path.insert(0, DIRECTORIO_RAIZ)

from modulos import utils
from modulos import jugador as mod_jugador
from modulos import narrativa


def main():
    print("=" * 60)
    print("  🎃 EL ÚLTIMO HALLOWEEN: LA MANSIÓN DEL CUERVO (1924) 🎃  ")
    print("=" * 60)
    print("\nBienvenido/a a la última noche de noviembre...")
    
    nombre = utils.leer_texto("Introduce el nombre de tu personaje: ", permitir_vacio=False)
    print("\nSelecciona tu arquetipo:")
    print(" 1) Detective (Alta resistencia física, linterna y cuaderno)")
    print(" 2) Ocultista (Alta cordura, amuleto y vela negra)")
    print(" 3) Médico (Equilibrado, botiquín y bisturí)")
    
    opc = utils.leer_entero("Elige tu rol [1-3]: ", 1, 3)
    mapa_arquetipos = {1: "detective", 2: "ocultista", 3: "medico"}
    arquetipo = mapa_arquetipos.get(opc, "detective")
    
    personaje = mod_jugador.crear_jugador(nombre, arquetipo)
    print(f"\n¡Comienza la pesadilla, {personaje['nombre']}!")
    
    escapo = False
    pacto = False
    
    # Bucle principal del juego navegando por las estancias
    while mod_jugador.esta_vivo(personaje) and personaje["habitacion_actual"] != "fin":
        print("\n" + mod_jugador.obtener_estado_formateado(personaje))
        sala = personaje["habitacion_actual"]
        
        if sala == "vestibulo":
            personaje["habitacion_actual"] = narrativa.escena_vestibulo(personaje)
        elif sala == "biblioteca":
            personaje["habitacion_actual"] = narrativa.escena_biblioteca(personaje)
        elif sala == "botica":
            personaje["habitacion_actual"] = narrativa.escena_botica(personaje)
        elif sala == "sotano":
            personaje["habitacion_actual"] = narrativa.escena_sotano(personaje)
        elif sala == "capilla":
            personaje["habitacion_actual"] = narrativa.escena_capilla(personaje)
        elif sala == "desvan_ritual":
            personaje["habitacion_actual"] = narrativa.escena_desvan_ritual(personaje)
        else:
            break
            
        if personaje["habitacion_actual"] == "victoria":
            escapo = True
            break
        elif personaje["habitacion_actual"] == "pacto":
            pacto = True
            break
        elif personaje["turno"] > 12:
            print("\n⏰ Las 12 campanadas de la medianoche han resonado... ¡El velo se cierra para siempre!")
            break
            
    cod_final, desc = narrativa.determinar_final(personaje, escapo, pacto)
    print("\n" + "=" * 60)
    print(f"  DESENLACE: {cod_final.upper()}  ")
    print("=" * 60)
    print(f"\n{desc}\n")
if __name__=="__main__":
    main()