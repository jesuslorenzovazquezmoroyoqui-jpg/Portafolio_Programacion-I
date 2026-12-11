ingreso_anual = float(input("Cual es su ingreso anual ?"))
if ingreso_anual < 10000:
    print("Usted no paga impuesto, porque su ingreso no aplica")

if ingreso_anual >1000:
    porcentaje = 0.05
    impuesto = ingreso_anual * porcentaje
    ingreso_neto = ingreso_anual - impuesto
    
    print("su ingreso anual es: ", ingreso_anual)
    print("El porcentaje aplicado es: ", porcentaje)
    print("El impuesto a pagar es: ", impuesto)
    print("El ingreso neto es: ", ingreso_neto)

if ingreso_anual > 20000:
    porcentaje = 0.10
    impuesto = ingreso_anual * porcentaje
    ingreso_neto = ingreso_anual - impuesto

    print("su ingreso anual es: ", ingreso_anual)
    print("El porcentaje aplicado es: ", porcentaje)
    print("El impuesto a pagar es: ", impuesto)
    print("El ingreso neto es: ", ingreso_neto)

if ingreso_anual > 35000:
    porcentaje = 0.15
    impuesto = ingreso_anual * porcentaje
    ingreso_neto = ingreso_anual - impuesto

    print("su ingreso anual es: ", ingreso_anual)
    print("El porcentaje aplicado es: ", porcentaje)
    print("El impuesto a pagar es: ", impuesto)
    print("El ingreso neto es: ", ingreso_neto)