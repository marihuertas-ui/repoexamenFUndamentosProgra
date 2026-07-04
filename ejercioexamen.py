partidos = {
   "MD01":["Argentina","Brasil","Lusail","Fase de Grupos","15/06","20:00"],
   "MD02":["España","Francia","Al Bayt","Fase de Grupos","16/06","18:00"],
   "MD03":["Chile","Uruguay","Education City","Fase de Grupos","17/06","16:00"],
   "MD04":["Alemania","Italia","974 Stadium","Octavos","20/06","21:00"],
   "MD05":["Portugal","Inglaterra","Al Thumama","Cuartos","24/06","19:00"],
   "MD06":["México","Japón","Lusail","Fase de Grupos","18/06","17:00"],
   "MD07":["Países Bajos","Bélgica","Al Bayt","Semifinal","29/06","20:00"],
   "MD08":["Brasil","España","Lusail","Final","03/07","21:00"]
}


entradas = {
   "MD01":[18000,250],
   "MD02":[15000,180],
   "MD03":[9000,0],
   "MD04":[20000,120],
   "MD05":[30000,80],
   "MD06":[10000,90],
   "MD07":[30000,40],
   "MD08":[50000,15]
}

def  stock_seleccion(seleccion):
    total = 0;
    for codigo in partidos:
        local = partidos[codigo][0]

        if local.lower() == seleccion.lower():
            total += entradas[codigo][1]

    print("Entradas disponibles:", total)

def busqueda_precio(precio_min, precio_max):   
 
    lista = []
    
    for codigo in entradas:

        precio = entradas[codigo][0]
        stock = entradas[codigo][1]

        if precio_min <= precio or precio <= precio_max and stock > 0:
            local = partidos[codigo][0]
            visita = partidos[codigo][1]

            lista.append(f"{local} vs {visita} -- {codigo}")
          #  lista.append(local,"vs", visita, "--", codigo)


    lista.sort()

    if len(lista) == 0:
            print("No hay partidos en ese rango de precios.")
    else:
            print("Los partidos encontrados son:")
            print(lista)


def menu():
   
   while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Stock por selección.")
        print("2. Buscar partidos por precio.")
        print("3. Actualizar precio de entrada.")
        print("4. Salir")
        print("====================================")
        
        opcion = input("Ingrese opción: ")
        # OPCIÓN 1
        if opcion == "1":

            seleccion = input("Ingrese seleccion ")

            stock_seleccion(seleccion)
        elif opcion == "2":


            try:
                precio_min = int(input("ingrese precio minimo"))
                precio_max = int(input("ingrese precio precio_max"))
                
                if precio_min> 0 and precio_max > 0 and precio_min < precio_max:
                
                     busqueda_precio(precio_min, precio_max)
                else:
                    print("Debe ingresar valores enteros") 
            except: 
 
                print("Debe ingresar valores enteros") 

            
            
             
        else:
            print("opcion invalida")






if __name__ == "__main__":
   menu()