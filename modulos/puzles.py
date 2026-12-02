def calcular_hora_reloj(hora_actual: int, horas_a_sumar: int) -> int:
    return ((hora_actual - 1 + horas_a_sumar) % 12) + 1

def evaluar_codigo_caja_fuerte(intento:str, codigo_secreto:str)->tuple:
    if len(intento) != len(codigo_secreto):
        return (0, 0)
    aciertos_posicion=0
    aciertos_fuera_posicion=0
    intentos_sobrantes=[]
    secretos_sobrantes=[]

    for i in range(len(intento)):
        if intento[i]==codigo_secreto[i]:
            aciertos_posicion+=1
        else:
            intentos_sobrantes+=[intento[i]]
            secretos_sobrantes+=[codigo_secreto[i]]
    for digito in intentos_sobrantes:
        for a in range(len(secretos_sobrantes)):
            if digito==secretos_sobrantes[a]:
                aciertos_fuera_posicion+=1
                secretos_sobrantes[a]=""
                resuelto=True
    return(aciertos_posicion, aciertos_fuera_posicion)

def evaluar_proximidad_ritual(codigo_secreto:int, intento:int)->str:
    if codigo_secreto==intento:
        return "EXACTO"
    elif codigo_secreto>intento:
        if codigo_secreto-intento<=15:
            return "ARDIENDO_MAYOR"
        else:
            return "FRIO_MAYOR"
    else:
        if intento-codigo_secreto<=15:
            return "ARDIENDO_MENOR"
        else:
            return "FRIO_MENOR"

def verificar_palabra_clave(intento:str, solucion:str)->bool:
    return intento.lower().strip() == solucion.lower().strip()

def desactivar_mecanismo(opcion_elegida:str, opciones_seguras:list)->bool:
    limpiar_opcion=opcion_elegida.lower().strip()
    for opcion in opciones_seguras:
        if limpiar_opcion==opcion.lower().strip():
            return True
    return False