mapa_mansion={"vestibulo": ["biblioteca", "botica", "sotano"],
    "biblioteca": ["vestibulo", "capilla"],
    "botica": ["vestibulo", "sotano"],
    "sotano": ["vestibulo", "botica", "capilla"],
    "capilla": ["biblioteca", "sotano", "desvan_ritual"],
    "desvan_ritual": ["capilla"]}

def determinar_final(jugador:dict, escapo_con_exito:bool, pacto_aceptado:bool=False)-> tuple:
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