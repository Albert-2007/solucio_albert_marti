import random

def crear_monstruo(tipo: str) -> dict:
    """
    Crea y devuelve el diccionario de atributos de un enemigo a partir del bestiario.
    si el tipo no existe, genera un 'cuervo_sombrio' por defecto.
    """
    bestiario = {
        "cuervo_sombrio": {"vida": 40, "ataque_min": 6, "ataque_max": 12, "debilidad": "linterna", "probabilidad_huida": 50},
        "espectro": {"vida": 55, "ataque_min": 8, "ataque_max": 16, "debilidad": "vela_negra", "probabilidad_huida": 35},
        "doctor_plaga": {"vida": 75, "ataque_min": 12, "ataque_max": 20, "debilidad": "amuleto", "probabilidad_huida": 20},
        "dama_del_velo": {"vida": 95, "ataque_min": 15, "ataque_max": 25, "debilidad": "bisturi", "probabilidad_huida": 10}
    }
    if tipo not in bestiario:
        tipo = "cuervo_sombrio"
        
    enemigo = dict(bestiario[tipo])
    enemigo["nombre"] = tipo
    return enemigo


def calcular_dano_jugador(jugador: dict, monstruo: dict, dados_manuales: int = None) -> tuple:
    """
    Calcula el daño del ataque del jugador aplicando un bonus de +10 si posee la debilidad del monstruo.
    """
    if dados_manuales is not None:
        dano_base = dados_manuales
    else:
        dado1 = random.randint(1, 6)
        dado2 = random.randint(1, 6)
        dano_base = dado1 + dado2
        
    inventario = jugador.get("inventario", [])
    if monstruo["debilidad"] in inventario:
        dano_critico = True
        dano_total = dano_base + 10
    else:
        dano_critico = False
        dano_total = dano_base
        
    return (dano_total, dano_critico)


def calcular_dano_monstruo(monstruo: dict, dado_manual: int = None) -> int:
    """
    Calcula y devuelve el daño del ataque del monstruo de forma aleatoria dentro de su rango o usa el valor manual indicado.
    """
    if dado_manual is not None:
        resultado_dado_manual = dado_manual
    else:
        resultado_dado_manual = random.randint(monstruo["ataque_min"], monstruo["ataque_max"])
    return resultado_dado_manual


def resolver_turno_combate(jugador: dict, monstruo: dict, accion: str, objeto: str = "", tirada_huida: int = None, dano_jugador_manual: int = None, dano_monstruo_manual: int = None) -> dict:
    """
    Resuelve un turno de combate, actualiza los estados del jugador y del monstruo y devuelve el diccionario con el resumen del turno.
    """
    resultado = {
        "huida_exitosa": False,
        "dano_monstruo_recibido": 0,
        "dano_jugador_recibido": 0,
        "cordura_cambio": 0,
        "monstruo_derrotado": False,
        "mensaje": ""
    }
    
    if accion == "huir":
        if tirada_huida is not None:
            tirada = tirada_huida
        else:
            tirada = random.randint(1, 100)
            
        if tirada <= monstruo["probabilidad_huida"]:
            resultado["huida_exitosa"] = True
            resultado["mensaje"] = "Has logrado escapar del combate como buen cobarde por ahora...."
        else:
            dano_enemigo = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
            jugador["vida"] -= dano_enemigo
            resultado["dano_monstruo_recibido"] = dano_enemigo
            resultado["mensaje"] = f"La retirada fue un fracaso y recibiste {dano_enemigo} de daño."
            
    elif accion == "atacar":
        dano_jugador, critico = calcular_dano_jugador(jugador, monstruo, dano_jugador_manual)
        monstruo["vida"] -= dano_jugador
        resultado["dano_jugador_recibido"] = dano_jugador
        
        if monstruo["vida"] <= 0:
            monstruo["vida"] = 0
            resultado["monstruo_derrotado"] = True
            if critico:
                resultado["mensaje"] = f"¡Golpe crítico de {dano_jugador}! Has derrotado al enemigo."
            else:
                resultado["mensaje"] = f"¡Golpe de {dano_jugador}! Has derrotado al enemigo."
        else:
            dano_enemigo = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
            jugador["vida"] -= dano_enemigo
            resultado["dano_monstruo_recibido"] = dano_enemigo
            resultado["mensaje"] = f"Atacas por {dano_jugador} y el monstruo contraataca por {dano_enemigo}"
            
    elif accion == "calmarse":
        jugador["cordura"] = jugador.get("cordura", 0) + 15
        resultado["cordura_cambio"] = 15
        dano_enemigo = calcular_dano_monstruo(monstruo, dano_monstruo_manual) // 2
        jugador["vida"] -= dano_enemigo
        resultado["dano_monstruo_recibido"] = dano_enemigo
        resultado["mensaje"] = f"Recuperas 15 de cordura y reduces el golpe enemigo a {dano_enemigo}."
        
    elif accion == "usar_item":
        dano_enemigo = calcular_dano_monstruo(monstruo, dano_monstruo_manual)
        jugador["vida"] -= dano_enemigo
        resultado["dano_monstruo_recibido"] = dano_enemigo
        resultado["mensaje"] = f"Usas {objeto}, pero el monstruo aprovecha para atacar haciéndote {dano_enemigo}."
        
    return resultado
