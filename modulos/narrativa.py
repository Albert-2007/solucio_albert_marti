from modulos import combate
mapa_mansion={"vestibulo": ["biblioteca", "botica", "sotano"],
    "biblioteca": ["vestibulo", "capilla"],
    "botica": ["vestibulo", "sotano"],
    "sotano": ["vestibulo", "botica", "capilla"],
    "capilla": ["biblioteca", "sotano", "desvan_ritual"],
    "desvan_ritual": ["capilla"]}

def escena_vestibulo(jugador:dict)-> str:
    '''
    acontecimientos que ocurren en el vestibulo
    '''
    print("Hubicacion actual: vestibulo")
    print("Ves tres puertas y la salida principal de la mansion.")
    print("1. Ir a la biblioteca")
    print("2. Ir a la botica")
    print("3. Ir al sotano")
    print("4. Escapar de la mansion por la puerta principal (recomendado para los que no quieren disfrutar el juego)")
    opcion=input("Elije una opcion (1-4):")
    jugador["turno"]+=1
    if opcion=="1":
        destino="biblioteca"
    elif opcion=="2":
        destino="botica"
    elif opcion=="3":
        destino="sotano"
    elif opcion=="4":
        destino="victoria"
    else: 
        print("Opción no válida, te quedas en el vestibulo.")
        destino="vestibulo"
    return destino

def escena_biblioteca(jugador:dict)->str:
    '''
    acontecimientos que ocurren en la biblioteca
    '''
    print("Hubicacion actual: biblioteca")
    print("Encuentras un libro antiguo sobre una mesa.")
    print("Has ganado 1 reliquia")
    jugador["reliquias"] += 1
    print("1. Volver al vestibulo")
    print("2. Ir a la capilla")
    opcion = input("Elige una opcion (1-2): ")
    jugador["turno"] += 1
    if opcion == "1":
        destino = "vestibulo"
    elif opcion == "2":
        destino = "capilla"
    else:
        destino = "biblioteca"
    return destino
    

def escena_botica(jugador:dict)->str:
    '''
    acontecimientos que ocurren en la botica
    '''
    print("Hubicacion actual: botica")
    print("Encuentras una poción curativa.")
    print("1. Volver al vestibulo")
    print("2. Ir al sotano")
    opcion = input("Elige una opcion (1-2): ")
    jugador["turno"] += 1
    
    if opcion == "1":
        destino = "vestibulo"
    elif opcion == "2":
        destino = "sotano"
    else:
        destino = "botica"
    return destino

def escena_sotano(jugador:dict)->str:
    '''
    acontecimientos que ocurren en el sotano
    '''
    print("Hubicacion actual: sotano")
    print("¡Un espectro te ataca en la oscuridad!")
    monstruo = combate.crear_monstruo("espectro")
    resultado = combate.resolver_turno_combate(jugador, monstruo, "atacar")
    print(resultado["mensaje"])
    if jugador["vida"] <= 0 or jugador["cordura"] <= 0:
        destino = "fin"
    else:
        print("1. Volver al vestibulo")
        print("2. Ir a la botica")
        print("3. Ir a la capilla")
        opcion = input("Elige una opcion (1-3): ")
        jugador["turno"] += 1
        if opcion == "1":
            destino = "vestibulo"
        elif opcion == "2":
            destino = "botica"
        elif opcion == "3":
            destino = "capilla"
        else:
            destino = "sotano"
    return destino

def escena_capilla(jugador:dict)->str:
    '''
    acontecimientos que ocurren en la capilla
    '''
    print("Hubicacion actual: Capilla")
    print("Sobre el altar brilla un objeto sagrado")
    jugador["reliquias"] += 1
    print("1. Ir a la biblioteca")
    print("2. Ir al sotano")
    print("3. Subir al desvan del ritual")
    opcion = input("Elige una opcion (1-3): ")
    jugador["turno"] += 1
    if opcion == "1":
        destino = "biblioteca"
    elif opcion == "2":
        destino = "sotano"
    elif opcion == "3":
        destino = "desvan_ritual"
    else:
        destino = "capilla"        
    return destino

def escena_desvan_ritual(jugador:dict)->str:
    '''
    acontecimientos que ocurren en desvan del ritual
    '''
    print("Hubicacion actual: Desvan del ritual")
    print("Una sombra te ofrece un pacto oscuro.")
    print("1. Rechazar el pacto y bajar a la capilla")
    print("2. Aceptar el pacto oscuro")    
    opcion = input("Elige una opción (1-2): ")
    jugador["turno"] += 1
    if opcion == "2":
        destino = "pacto"
    else:
        destino = "capilla"
    return destino

def determinar_final(jugador:dict, escapo_con_exito:bool, pacto_aceptado:bool=False)-> tuple:
    """
    Determina el desenlace de la partida segun la vida, cordura, turnos, reliquias y decisiones del jugador.
    """
    if jugador["vida"]<=0:
        return ("colapso_fisico", "tu cuerpo no ha soportado las heridas y has caido en la oscuridad.")
    elif jugador["cordura"]<=0:
        return("locura_eterna", "tu mente se ha quebrado por completo ante los horrores de la mansion.")
    elif pacto_aceptado:
         return ("pacto_sombrio", "has aceptado el trato de las sombras, salvando tu vida a cambio de tu alma.")
    elif escapo_con_exito and jugador["turno"]<=12:
        if jugador["reliquias"]>=2 and jugador["vida"]>=50 and jugador["cordura"]>=50:
            return ("victoria_legendaria", "has escapado integro con las reliquias necesarias para sellar la maldicion.")
        elif jugador["reliquias"]>=1:
            return ("victoria_agonica", "has logrado huir con al menos una reliquia pero al borde del colapso.")
        else:
            return ("huida_cobarde", "has huido con vida de la mansion, pero sin ninguna reliquia.")
    else:
        return ("atrapado_en_la_niebla", "el tiempo se ha agotado o no has logrado escapar la niebla te consume.")