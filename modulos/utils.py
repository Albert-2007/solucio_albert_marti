import random

def leer_entero(mensaje:str, minimo:int, maximo:int)-> int:

    while True:
        try:
            entry=input(f"{mensaje}[{minimo}-{maximo}:]")
            numero=int(entry)
            if minimo<=numero<=maximo:
                return numero
            else:
                print(f"Error: El numero debe estar entre. {minimo} y el {maximo}")
        except ValueError:
            print("Error: Debes de introducir un numero entero valido.")

def leer_texto(mensaje:str, opciones_validas:list=None, permitir_vacio:bool=False)->str:
    while True:
        texto=input(f"{mensaje}:").lower().strip()
        if not permitir_vacio and texto=="":
            print("Error:El texto no puede estar vacio.")
        elif opciones_validas is not None and texto not in [lista_opciones.lower() for lista_opciones in opciones_validas]:
            print(f"Error: opcion invalida, las opciones validas son:{opciones_validas}")
        else:
            return texto

def tirar_dados(caras:int=6, cantidad:int=1, valor_forzado:int=None)->int:
    if valor_forzado is not None:
        return valor_forzado
    if cantidad<=0:
        return 0
    if caras<2:
        caras=2
    total=0
    for i in range (cantidad):
        total += random.randint(1, caras)
    return total

def comprobar_probabilidad(porcentaje:int, valor_azar:int=None)-> bool:
    if porcentaje<=0:
        return False
    elif porcentaje>=100:
        return True
    if valor_azar is not None:
        tirar_dados=valor_azar
    else:
        tirar_dados=random.randint(1, 100)
    return tirar_dados<=porcentaje