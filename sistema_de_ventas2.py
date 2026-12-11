def mostrar_titulo():
    print("\n**** Tienda de objetos Yaqui: La Yaquesita ****\n")

def calcular_subtotal(precio, cantidad):
    return precio * cantidad

def calcular_descuento(subtotal):
    return subtotal * 0.10 if subtotal >= 1000 else 0

def calcular_total(subtotal, descuento):
    return subtotal - descuento

def mostrar_resumen(cliente, subtotal, descuento, total):
    print(f"\n--- Resumen ---\nCliente: {cliente}\nSubtotal: ${subtotal}\nDescuento: ${descuento}\nTotal: ${total}\n")



Productos = {"Tenabris": 100, "sewa": 300, "Mascara": 500, "Rosario": 750}

mostrar_titulo()
nombre = input("Ingrese su nombre: ")

while True:
    for prod, precio in Productos.items():
        print(f"La {prod} cuesta ${precio}")
    
    eleccion = input("\n¿Qué producto comprará?: ")
    
    if eleccion in Productos:
        cant = int(input("¿Cantidad?: "))
        sub = calcular_subtotal(Productos[eleccion], cant)
        desc = calcular_descuento(sub)
    
        mostrar_resumen(nombre, sub, desc, calcular_total(sub, desc))
    else:
        print("Producto no válido.")
        
    if input("¿Desea realizar otra compra? (si/no): ").lower() != "si":
        break

print("Gracias por su compra.")