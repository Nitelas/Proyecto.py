import re

futbolistas = {"Cristiano Ronaldo": ["Al-Nssr",986,37], "Mbappe" : ["Real Madrid",444,30],"Lamine Yamal" : ["FC Barcelona",73,10],"Nico Paz" : ["Como",44,8]}

print(futbolistas)


def insert (futbolistas):
    
    """
    Añade un nuevo futbolista a la base de datos.

    Pide al usuario el nombre, equipo, goles y títulos
    del futbolista y guarda sus datos en el diccionario.

    Parámetros:
        futbolistas (dict): Diccionario donde se almacenan los jugadores.
    """
    
    jugador = input("Introduce el jugador que quieras añadir: ")

    if  jugador == "" or re.search(r'[0-9@#$%&/*!?]', jugador):
        print("El campo jugador no puede conener numeros,caracteres especiales, ni estar en blanco")
        return

    equipo= input("Introduce su equipo: ")

    if equipo == "" or re.search(r'[0-9@#$%&/*!?]', equipo):
         print("El campo equipo no puede conener numeros,caracteres especiales, ni estar en blanco")
         return

    try:
        goles = int(input("Introduce su numero de goles: "))
        if goles < 0:
            print("El campo goles no puede ser negativo")
            return
    except ValueError:
        print("El campo goles solo puede contener numeros enteros")
        return

    try:
        palmares = int(input("Introduce su numero de titulos: "))
        if palmares < 0:
            print("El campo palmares no puede ser negativo")
            return
    except ValueError:
        print("El campo palmares solo puede contener numeros enteros")
        return
    
    valores = []
    
    valores.append(equipo)
    valores.append(goles)
    valores.append(palmares)
    
    futbolistas[jugador] = valores
    
    print(futbolistas)

def buscar (futbolistas):
    
    """
    Busca un futbolista por su nombre y muestra sus datos.

    Parámetros:
        futbolistas (dict): Diccionario donde se almacenan los jugadores.

    Gestiona el error KeyError si el jugador no existe.
    """
    
    try:
        palabraBuscada = input("Introduce el Jugador que quieras buscar: ")
        print (f"El jugador {palabraBuscada} tiene {futbolistas[palabraBuscada][1]} goles, juega en el {futbolistas[palabraBuscada][0]} y tiene {futbolistas[palabraBuscada][2]} titulos ")
    
    except KeyError:
        print("El jugador que has escrito no se encuentra dentro de la base de datos")
    


def modify(futbolistas):
    """
    Modifica uno de los datos de un futbolista existente.

    Permite cambiar su equipo, número de goles o número de títulos.

    Parámetros:
        futbolistas (dict): Diccionario donde se almacenan los jugadores.

    Gestiona errores si el jugador no existe o si se introducen
    valores no válidos para los campos numéricos.
    """
    
    try:
        jugador = input("Introduce el nombre del jugador que quieres modificar: ")

        print(f"Datos actuales de {jugador}: {futbolistas[jugador]}")
        print("¿Qué dato quieres modificar?")
        print("1. Equipo")
        print("2. Goles")
        print("3. Titulos")

        opcion = input("Elige una opción (1-3): ")

    except KeyError:
        print("El jugador no se encuentra dentro de la base de datos")
        return

    if opcion == "1":
        nuevo_equipo = input("Introduce el equipo de dicho jugador: ")

        if nuevo_equipo.isdigit():
            print("Error: El campo equipo no acepta numeros.")
        else:
            futbolistas[jugador][0] = nuevo_equipo
            print("Equipo actualizado:", futbolistas[jugador])

    elif opcion == "2":
        try:
            nuevos_goles = int(input("Introduce los nuevos goles: "))
            futbolistas[jugador][1] = nuevos_goles
            print("Goles actualizados:", futbolistas[jugador])

        except ValueError:
            print("Error: Los goles deben ser un número entero.")

    elif opcion == "3":
        try:
            nuevos_titulos = int(input("Introduce la nueva cantidad de titulos: "))
            futbolistas[jugador][2] = nuevos_titulos
            print("Titulos actualizados:", futbolistas[jugador])

        except ValueError:
            print("Error: Los titulos deben ser un número entero.")

    else:
        print("Opción no válida.")

    
   
def delete(futbolistas):
    """
    Elimina un futbolista de la base de datos.

    Comprueba que el nombre no esté vacío, que no contenga
    números o determinados símbolos y que el jugador exista.

    Parámetros:
        futbolistas (dict): Diccionario donde se almacenan los jugadores.
    """
    jugador = input("Introduce el jugador que quieras eliminar: ")

    if jugador == "" or re.search(r'[0-9@#$%&/*!?]', jugador):
        print("El nombre no puede estar vacío ni contener números o símbolos.")
    elif jugador not in futbolistas:
        print("Este jugador no se encuentra dentro de la base de datos")
    else:
        del futbolistas[jugador]
        print("Jugador eliminado")
        print(futbolistas)

def mostrar_todos(futbolistas):
    """
    Muestra todos los futbolistas almacenados en la base de datos.

    Parámetros:
        futbolistas (dict): Diccionario donde se almacenan los jugadores.
    """
    
    for clave in futbolistas.keys():
        print("El jugador " + clave)
        print("tiene los siguientes datos" + str(futbolistas[clave]))

        

opcion = ""

# Menú principal: se repite hasta que el usuario elija salir.

while opcion != 6:
    print("===================")
    print("MENU DE NAVEGACION")
    print("==================")
    print("1) Añadir")
    print("2) Buscar")
    print("3) Modificar")
    print("4) Eliminar")
    print("5) Mostrar todo")
    print("6) Salir")
    
    opcion = input("Elige una opción (1-6):")
    
    if opcion == "1":
        insert(futbolistas)
    elif opcion == "2":
        buscar(futbolistas)
    elif opcion == "3":
        modify(futbolistas)
    elif opcion == "4":
        delete(futbolistas)
    elif opcion == "5":
        mostrar_todos(futbolistas)
    elif opcion == "6":
        print("Saliendo del programa... ¡Hasta luego!")
    else:
        print("Opción no válida. Escribe un número del 1 al 6.")
        

