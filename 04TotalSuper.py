# el programa debe pedir el costro de 3 productos y mostrar el total

# Pedimos el costo de los 3 productos y los convertimos a decimales
producto1 = float(input("Introduce el costo del primer producto: "))
producto2 = float(input("Introduce el costo del segundo producto: "))
producto3 = float(input("Introduce el costo del tercer producto: "))
producto4 = float(input("Introduce el costo del cuarto producto: "))
# Calculamos la suma base de los tres productos
total_bruto = producto1 + producto2 + producto3 + producto4

# Calculamos el impuesto (18% del total base)
igv = total_bruto * 0.18

# Sumamos el total base más el impuesto para tener el monto final
total_a_pagar = total_bruto + igv

# Mostramos los resultados en la pantalla
print("---------------------------------")
print("Total neto de los productos:", total_bruto)
print("IGV (18%):", round(igv,2))
print("Total final a pagar:", round(total_a_pagar,3))
print("Gracias por su compra")
print("---------------------------------")