'''EJERCICIO 4 BOLETOS DE CINE'''

class pelicula:
    def __init__(self, nombre):
        self.nombre = nombre

class boleto:
    def __init__(self, tipo, precio):
        self.tipo = tipo
        self.precio = precio

    def mostrar(self):
        print("Boleto de tipo", self.tipo, "Precio de:", self.precio)

print("PELICULAS DISPONIBLES")
pelicula1 = pelicula("El resplandor")
pelicula2 = pelicula("Rojo amanecer")
pelicula3 = pelicula("Shrek")

print("1.", pelicula1.nombre)
print("2.", pelicula2.nombre)
print("3.", pelicula3.nombre)

peliculaSeleccionada = input("INGRESE EL NUMERO DE LA PELICULA: ")

if peliculaSeleccionada == "1":
    print("Pelicula seleccionada:", pelicula1.nombre)
elif peliculaSeleccionada == "2":
    print("Pelicula seleccionada:", pelicula2.nombre)
elif peliculaSeleccionada == "3":
    print("Pelicula seleccionada:", pelicula3.nombre)
else:
    print("Pelicula no valida")

tipoBoleto = input("INGRESE EL TIPO DE BOLETO (General, VIP o estudiante): ")
if tipoBoleto == "General":
    boletoSeleccionado = boleto("General", 80)
elif tipoBoleto == "VIP":
    boletoSeleccionado = boleto("VIP", 150)
elif tipoBoleto == "estudiante":
    boletoSeleccionado = boleto("estudiante", 50)
else:
    boletoSeleccionado = None
    print("boleto es", tipoBoleto)

if boletoSeleccionado:
    boletoSeleccionado.mostrar()

totalBoletos = int(input("INGRESE EL NUMERO DE BOLETOS:"))
if totalBoletos > 0:
    if boletoSeleccionado:
        totalAPagar = boletoSeleccionado.precio * totalBoletos
        print("Total a pagar:", totalAPagar)
    else:
       if totalBoletos == 1:
           print("Total a pagar:", totalAPagar)
elif totalBoletos <= 0:
    print("No se puede comprar boletos")
