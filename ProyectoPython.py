import re

futbolistas = {"Cristinao Ronaldo": ["Al-Nssr",986,37], "Mbappe" : ["Real Madrid",444,"30"],"Lamine Yamal" : ["FC Barcelona",73,10],"Nico Paz" : ["Como",44,8]}

print(futbolistas)


def insert (futbolistas):

    terminado = False 

    while terminado != True :


        Equipo = input("Introduce un equipo: ")
        Jugador = input("Introduce el jugador de futbol de dicho equipo ")
        resultado = re.search(r'[0-9]', Equipo)
        resultado2 = re.search(r'[0-9]', Jugador)
        caracteres = re.search(r'[@#$%&/*!?]', Equipo)
        caracteres2 = re.search(r'[@#$%&/*!?]', Jugador)

        if Equipo == "" or Jugador == "":
            print( "No puedes dejar ningun campo en blanco ")

        elif resultado or resultado2 or caracteres or caracteres2 :
            print("No se pueden introducir numeros en los campos, ni caracteres especiales")
        
        else:
            futbolistas[Jugador] = Equipo
            terminado = True

def buscar (futbolistas):

    palabraBuscada = input("Introduce el Jugador que quieras buscar: ")

    if palabraBuscada in futbolistas:
        print(f"El Jugador {palabraBuscada} juega en el {futbolistas[palabraBuscada]}")

    else:
        return "El jugador que buscar no esta en la lista"

import re

def modify(futbolistas):
    jugador = input("Introduce el nombre del jugador que quieres modificar: ")

    if jugador not in futbolistas:
        print("Error: Ese jugador no existe en el diccionario.")
        return

    print(f"Datos actuales de {jugador}: {futbolistas[jugador]}")
    print("¿Qué dato quieres modificar?")
    print("1. Equipo")
    print("2. Goles")
    print("3. Edad / Dorsal")
    
    opcion = input("Elige una opción (1-3): ")

    if opcion == "1":
        nuevo_equipo = input("Introduce el nuevo equipo: ")
        if nuevo_equipo == "" or re.search(r'[0-9@#$%&/*!?]', nuevo_equipo):
            print("Error: El equipo no puede estar vacío ni tener números o símbolos.")
        else:
            # Modificamos solo la posición 0 de la lista (Equipo)
            futbolistas[jugador][0] = nuevo_equipo
            print("Equipo actualizado:", futbolistas[jugador])

    elif opcion == "2":
        nuevos_goles = input("Introduce los nuevos goles: ")
        if not nuevos_goles.isdigit():
            print("Error: Los goles deben ser un número entero.")
        else:
            # Modificamos solo la posición 1 de la lista (Goles)
            futbolistas[jugador][1] = int(nuevos_goles)
            print("Goles actualizados:", futbolistas[jugador])

    elif opcion == "3":
        nuevo_numero = input("Introduce la nueva edad/dorsal: ")
        if not nuevo_numero.isdigit():
            print("Error: Debe ser un número entero.")
        else:
            # Modificamos solo la posición 2 de la lista (Edad/Dorsal)
            futbolistas[jugador][2] = int(nuevo_numero)
            print("Edad/Dorsal actualizado:", futbolistas[jugador])

    else:
        print("Opción no válida.")


def modify(futbolistas):
    jugador = input("Introduce el nombre del jugador que quieres modificar: ")

    if jugador not in futbolistas:
        print("Error: Ese jugador no existe en el diccionario.")
        return

    print(f"Datos actuales de {jugador}: {futbolistas[jugador]}")
    print("¿Qué dato quieres modificar?")
    print("1. Equipo")
    print("2. Goles")
    print("3. Edad / Dorsal")
    
    opcion = input("Elige una opción (1-3): ")

    if opcion == "1":
        nuevo_equipo = input("Introduce el nuevo equipo: ")
        if nuevo_equipo == "" or re.search(r'[0-9@#$%&/*!?]', nuevo_equipo):
            print("Error: El equipo no puede estar vacío ni tener números o símbolos.")
        else:
            # Modificamos solo la posición 0 de la lista (Equipo)
            futbolistas[jugador][0] = nuevo_equipo
            print("Equipo actualizado:", futbolistas[jugador])

    elif opcion == "2":
        nuevos_goles = input("Introduce los nuevos goles: ")
        if not nuevos_goles.isdigit():
            print("Error: Los goles deben ser un número entero.")
        else:
            # Modificamos solo la posición 1 de la lista (Goles)
            futbolistas[jugador][1] = int(nuevos_goles)
            print("Goles actualizados:", futbolistas[jugador])

    elif opcion == "3":
        nuevo_numero = input("Introduce la nueva edad/dorsal: ")
        if not nuevo_numero.isdigit():
            print("Error: Debe ser un número entero.")
        else:
            # Modificamos solo la posición 2 de la lista (Titulos)
            futbolistas[jugador][2] = int(nuevo_numero)
            print("Edad/Dorsal actualizado:", futbolistas[jugador])

    else:
        print("Opción no válida.")


def delete(futbolistas):
    jugador = input("Introduce el jugador que quieras eliminar: ")

    if jugador == "" or re.search(r'[0-9@#$%&/*!?]', jugador):
        print("El nombre no puede estar vacío ni contener números o símbolos.")
    elif jugador not in futbolistas:
        print("Este jugador no se encuentra dentro de la base de datos")
    else:
        del futbolistas[jugador]
        print("Jugador eliminado")
        print(futbolistas)


opcion = input("Elige una opción (1-6):")
    
if opcion == "1":
    añadir(futbolistas)
elif opcion == "2":
    buscar(futbolistas)
elif opcion == "3":
    modificar(futbolistas)
elif opcion == "4":
    eliminar(futbolistas)
elif opcion == "5":
    mostrar_todos(futbolistas)
elif opcion == "6":
    print("Saliendo del programa... ¡Hasta luego!")
else:
    print("Opción no válida. Escribe un número del 1 al 6.")