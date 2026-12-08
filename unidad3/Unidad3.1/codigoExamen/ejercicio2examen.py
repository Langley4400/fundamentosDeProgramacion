'''EJERCICIO 2:ESCRIBIR UN PROGRAMA QUE REQUIERA CONTROLAR PRODUCTOS DE PAPELERIA '''


class Producto:
    def __init__(self, nombre, precio, piezas):
        self.nombre = nombre
        self.precio = precio
        self.piezas = piezas

    def mostrar(self):
        print(self.nombre, self.precio, self.piezas)

    def vender(self, cantidad):
        if cantidad <= self.piezas:
            total = self.precio * cantidad
            self.piezas = self.piezas - cantidad
            print("Total de venta:", total)
            print("Piezas restantes:", self.piezas)
        else:
            print("No hay suficientes")


producto1 = Producto("Cuadernos", 45, 10)
producto2 = Producto("Plumas", 12, 3)

producto1.vender(4)
producto2.vender(5)

producto1.mostrar()
producto2.mostrar()