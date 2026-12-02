def calcular_estado_mental(cordura:int, vida:int)->str:
    if cordura<=0 or vida<=0:
        return "CATATONICO"
    elif cordura<35 or (cordura<50 and vida<30):
        return "PARANOICO"
    elif cordura<70 or vida<45:
        return "INQUIETO"
    else:
        return "ESTABLE"

def crear_jugador(nombre:str, arquetipo:str="detective")->dict:
    datos_arquetipos={"detective":{"vida_max":110, "cordura_max":90, "inventario":["linterna","cuaderno"]},
                  "ocultista":{"vida_max":85, "cordura_max":120, "inventario":["amuleto", "vela_negra"]},
                  "medico":{"vida_max":100, "cordura_max":100, "inventario":["botiquin", "bisturi"]}}
    arquetipo_selecionado=arquetipo.lower().strip()
    if arquetipo_selecionado not in datos_arquetipos:
        arquetipo_selecionado="detective"
    
    datos=datos_arquetipos[arquetipo_selecionado]
    vida_inicial=datos["vida_max"]
    cordura_inicial=datos["cordura_max"]
    return {"nombre":nombre, 
            "arquetipo":arquetipo_selecionado,
            "vida":vida_inicial,
            "vida_max":datos["vida_max"],
            "cordura":cordura_inicial,
            "cordura_max": datos["cordura_max"],
            "estado_mental":calcular_estado_mental(cordura_inicial, vida_inicial),
            "inventario": datos["inventario"],
            "turno":1, 
            "reliquias":0, 
            "habitacion":"vestibulo",}

def modificar_vida(jugador:dict, cantidad:int)->int:
    vida_jugador=jugador["vida"]+cantidad
    if vida_jugador<0:
        vida_jugador=0
    elif vida_jugador>jugador["vida_max"]:
        vida_jugador=jugador["vida_max"]
    jugador["vida"]=vida_jugador
    jugador["estado_mental"]=calcular_estado_mental(jugador["cordura"], jugador["vida"])
    return jugador["vida"]

def modificar_cordura(jugador:dict, cantidad:int, tiene_luz:bool=False)->int:
    if cantidad<0:
        if tiene_luz == True:
            cantidad=int(cantidad/2)
        if jugador["turno"] % 3==0:
            cantidad -=4
    cordura_jugador=jugador["cordura"]+ cantidad
    if cordura_jugador<0:
        cordura_jugador=0
    elif cordura_jugador>jugador["cordura_max"]:
        cordura_jugador=jugador["cordura_max"]
    jugador["cordura"]= cordura_jugador
    jugador["estado_mental"]=calcular_estado_mental(jugador["cordura"],jugador["vida"])
    return jugador["cordura"]

def agregar_item(jugador:dict, item:str, limite:int=4)->bool:
    item_adquirido=item.lower().strip()
    if item_adquirido!=""and len(jugador["inventario"])< limite and item_adquirido not in jugador["inventario"]:
        jugador["inventario"] += [item_adquirido]
        return True
    return False

def eliminar_item(jugador:dict, item:str)->bool:
    item_eliminado= item.lower().strip()

    if item_eliminado not in jugador["inventario"]:
        return False
        
    inventario_jugador = []
    for objeto in jugador["inventario"]:
        if objeto != item_eliminado:
            inventario_jugador += [objeto]
            
    jugador["inventario"] = inventario_jugador
    return True

def tiene_item(jugador: dict, item: str)->bool:
    consulta_item=item.lower().strip()
    return consulta_item in jugador["inventario"]

def usar_item(jugador:dict, item:str)->str:
    equipar_item=item.lower().strip()
    if not tiene_item(jugador, equipar_item):
        return f"Error: No tienes'{equipar_item}' en tu inventario."
    if equipar_item=="botiquin":
        modificar_vida(jugador, 35)
        eliminar_item(jugador, equipar_item)
        return "Has usado botiquin, te has recuperado 35 puntos de vida."
    elif equipar_item == "amuleto":
        modificar_cordura(jugador, 30)
        eliminar_item(jugador, equipar_item)
        return "Has usado un amuleto, te has recuperado 30 puntos de cordura."
    elif equipar_item == "vela_negra":
        modificar_cordura(jugador, 20)
        modificar_vida(jugador, 15)
        eliminar_item(jugador, equipar_item)
        return "Has usado una vela negra te has recuperado 20 puntos de cordura y 15 de vida."
    elif equipar_item == "tonico":
        modificar_vida(jugador, 20)
        modificar_cordura(jugador, 15)
        eliminar_item(jugador, equipar_item)
        return "Has usado un tonico, te has recuperado 20 puntos de vida y 15 puntos de cordura."
    else:
        return f"El objeto '{equipar_item}' no es consumible." 

def esta_vivo(jugador:dict)->bool:
    return jugador ["vida"]>0 and jugador["cordura"]>0

def obtener_estado_formateado(jugador:dict)-> str:
    if len(jugador["inventario"])==0:
        objetos="vacio"
    else:
        objetos=""
        for i in range(len(jugador["inventario"])):
            objetos += jugador["inventario"][i]
            if i <len(jugador["inventario"])-1:
                objetos+=", "
    estado_actual = calcular_estado_mental(jugador["cordura"], jugador["vida"])
    panel=(
        f"Estado de {jugador['nombre']} ({jugador['arquetipo']})\n"
        f"Turno: {jugador['turno']} habitacion: {jugador['habitacion']} | Reliquias: {jugador['reliquias']}\n"
        f"Vida: {jugador['vida']}/{jugador['vida_max']} cordura: {jugador['cordura']}/{jugador['cordura_max']}\n"
        f"Estado mental: {estado_actual}\n"
        f"Inventario: {objetos}"
    )
    return panel