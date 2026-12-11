# Los objetos en el "menu" son cosas de la comunidad Yoeme-Yaqui

Tenabris = 50
Rosario = 90
Paño = 95
sewa = 250
Careta_Pajkola = 300
Bules = 320
Guarabochas = 400

Nombres = ["Tenabris", "Rosario", "Paño", "sewa", "Careta_Pajkola", "Bules", "Guarabochas"]
Precios = [Tenabris, Rosario, Paño, sewa, Careta_Pajkola, Bules, Guarabochas]

subtotal = 0
carrito = []
pregunta = ""

print("Tienda de objectos: La Yaquesita")

while pregunta != "0":
    print("\n--------- MENU ---------")
    Jitari = 0
    while Jitari < 7:
        print(Nombres[Jitari], "cuesta", Precios[Jitari])
        Jitari += 1
        
    print("0 cuesta Salir y pagar")
    print("------------------------")
    
    pregunta = input("Que cosa quieres comprar? (Escribe el nombre o 0 para salir): ")
    
    if pregunta == "0":
        break
        
    posicion = 0
    encontrado = False
    
    while posicion < 7:
        if Nombres[posicion] == pregunta:
            print("Agregaste", Nombres[posicion], "por $", Precios[posicion])
            subtotal += Precios[posicion]
            carrito.append(Nombres[posicion])
            encontrado = True
        posicion += 1
        
    if encontrado == False:
        print("Objeto no encontrado. Escribe el nombre tal como aparece en el menú.")

if subtotal > 500:
    descuento = subtotal * 0.15
else:
    descuento = 0

total = subtotal - descuento

print("\n--- RECIBO FINAL ---")
print("Tienda: La Yaquesita")
print("Productos seleccionados:", carrito)
print("Subtotal: $", subtotal)
print("Descuento aplicado: $", descuento)
print("Total final a pagar: $", total)





