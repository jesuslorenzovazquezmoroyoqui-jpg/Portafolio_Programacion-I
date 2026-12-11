jitari = []

while True:
    print("\n-----Lista de objectos para la cuaresma-----\n")
    print("1. Agregar un objecto")
    print("2. Ver los objectos")
    print("3. Eliminar objectos")
    print("4. buscar objectos")
    
    pregunta = input("Buenos dias, que desea hacer?: ")
    if pregunta == "1":
        cosa = input("Agregue las cosas de la cuaresma. si ya no quiere agregar mas, precione (1) ")
        if cosa == "1":
            break
        
        jitari.append(cosa)

    elif pregunta == "2":
        print("\nLista de objectos añadidos\n")
        if len(jitari) > 0:
            for i in jitari:
                print(i)
        else:
            print("No hay obectos en la lista")

    elif pregunta == "3":
        if len(jitari) > 0:
            for i in jitari:
                print(i)
            eliminar_objecto = input("selecione el objecto que quiera eliminar: ")
            if eliminar_objecto in jitari:
                jitari.remove(eliminar_objecto)
                print("Objecto", eliminar_objecto, "ha sido elimunado")
            else:
                print("Objecto no encontrado")
        else:
            print("No hay objectos en la lista")

    elif pregunta == "4":
        if len(jitari) > 0:
            while True:
                obj_buobj_buscar = input("Escriba el nombre del objcto qu quiera buscar, si no, escriba (salir)\n")
                if obj_buobj_buscar.lower() == "salir":
                    break
                elif obj_buobj_buscar in jitari:
                    print("Objecto", obj_buobj_buscar, "si esta en la lista\n")
                else:
                    print("Objecto no encontrado, vuelva a intentar otra vez")
        else:
            print("No hay objectos")
                                       
        
        