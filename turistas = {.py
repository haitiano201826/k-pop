turistas = {
    "001": ["John Doe", "Estados Unidos", "12-01-2024"],
    "002": ["Emily Smith", "Estados Unidos", "23-03-2024"],
    "012": ["Julian Martinez", "Argentina", "19-09-2023"],
    "014": ["Agustin Morales", "Argentina", "28-03-2024"],
    "005": ["Carlos Garcia", "Mexico", "10-05-2024"],
    "006": ["Maria Lopez", "Mexico", "08-12-2023"],
    "007": ["Joao Silva", "Brasil", "20-06-2024"],
    "003": ["Michael Brown", "Estados Unidos", "05-07-2023"],
    "004": ["Jessica Davis", "Estados Unidos", "15-11-2024"],
    "008": ["Ana Santos", "Brasil", "03-10-2023"],
    "010": ["Martin Fernandez", "Argentina", "13-02-2023"],
    "011": ["Sofia Gomez", "Argentina", "07-04-2024"],
} 

def turista_por_pais(pais):
    turistas_encontrados=[]


    for codigo in turistas:
        if turistas[codigo][1].lower()==pais.lower():
            turistas_encontrados.append(turistas[codigo][0])
    
    if len(turistas_encontrados)>0:
        print(turistas_encontrados)
    else:
        print("no hay turistas encontrados en ese pais ")
def turistas_por_mes(mes):
     contador=0
     total=len(turistas)#universo total

     for codigo in turistas:
          fecha=turistas[codigo][2]
          mes_fecha=int(fecha[3:5])

          if mes_fecha==mes:
               contador+=1

               porcentaje=(contador/total)*100
               return round(porcentaje,1)
def elimina_turista():
    nombre_eliminar =input("ingrese el nombre del turistas a eliminar: ").lower()
    clave_eliminar=""
    for codigo in turistas:
        nombre= turistas[codigo][0]

        if nombre.lower()==nombre_eliminar:
            clave_eliminar=codigo

        
    if clave_eliminar!="":
        del turistas[clave_eliminar]
        print("turiste eliminado con exito")
    else:
        print("turista no encontrado. no se pudo eliminar")




while True:
    print("""*** MENU PRINCIPAL ***
    1.- Turistas por país.
    2.- Turista por mes.
    3.- Eliminar turista.
    4.- Salir """)


    opcion=int(input("ingrese la opcion que desea: "))


    if opcion==1:
        pais=input("ingrese el pais: ")
        turista_por_pais(pais)
    elif opcion==2:
        mes=int(input("ingrese mes: "))
        while mes<1 or mes>12:
            print("debe ingresar un valor entre 1 y 12 intentelo nuevamente")
            mes=int(input("ingrese mes: "))
        mesRetornado= turistas_por_mes(mes)
        print(f"el numero de turistas equivale al {mesRetornado}% del total")
    elif opcion==3:
        elimina_turista()
    elif opcion==4:
        print("programa terminado..")
        break
    else:
        print("debe ingresar una opcion valida ")