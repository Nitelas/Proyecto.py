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


def modify(futbolistas):
    input("introduce el jugador que uieres editar")
    
    





        
    





insert(futbolistas)
print(futbolistas)
buscar(futbolistas)