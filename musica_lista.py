canciones = ["1.Te metiste","2.La cucaracha","3.La maria", "4.El empanada", "5.El mochomo"]
artista = ["1.Ariel Camacho", "2.Vicente Fernandez", "3.Julion Alvarez", "4.Los huracanes", "5.Jose Jose"]

print("Lista de mis canciones favoritas\n")

with open("canciones.tst", "w") as archivos:
    archivos.write("\n".join(canciones))
    archivos.write("\n")
    archivos.write("\n".join(artista))

with open("canciones.tst", "r") as archivos:
    contenido = archivos.read()
    print(contenido)