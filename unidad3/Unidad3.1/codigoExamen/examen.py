'''EJERCICIO 1. ESCRIBIR UN PROGRAMA QUE REGISTRE MASCOTAS EN UNA VETERINARIA'''


class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentarse(self):
        print("Soy", self.nombre, "un", self.especie,
              "de", self.edad, "años")

    def cumplir_anios(self):
        self.edad = self.edad + 1


mascota1 = Mascota("Firulais", "perro", 3)
mascota2 = Mascota("Michi", "gato", 2)

mascota1.cumplir_anios()

mascota1.presentarse()
mascota2.presentarse()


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
        else:
            print("No hay suficientes")


producto1 = Producto("Cuadernos", 45, 10)
producto2 = Producto("Plumas", 12, 3)

producto1.vender(4)
producto2.vender(5)

producto1.mostrar()
producto2.mostrar()

'''EJERCICIO 3. CODIGO DE PERSONAL DE RESTAURANTE'''

class Empleado:
    def __init__(self, nombre, sueldo):
        self.nombre = nombre
        self.sueldo = sueldo

    def presentarse(self):
        print("Soy", self.nombre, "y gano", self.sueldo)


class Cocinero(Empleado):
    def __init__(self, nombre, sueldo, especialidad):
        super().__init__(nombre, sueldo)
        self.especialidad = especialidad

    def cocinar(self):
        print(self.nombre, "prepara", self.especialidad)


class Cajero(Empleado):
    def __init__(self, nombre, sueldo, caja):
        super().__init__(nombre, sueldo)
        self.caja = caja

    def cobrar(self, monto):
        print(self.nombre, "cobra", monto)


cocinero1 = Cocinero("Luis", 12000, "chilaquiles")
cajero1 = Cajero("Ana", 10000, 2)

cocinero1.presentarse()
cocinero1.cocinar()

cajero1.presentarse()
cajero1.cobrar(250)

'''EJERCICIO 4 BOLETOS DE CINE'''

from abc import ABC, abstractmethod

class Boleto(ABC):
    def __init__(self, pelicula):
        self.pelicula = pelicula

    @abstractmethod
    def precio(self):
        pass


class General(Boleto):
    def precio(self):
        return 80


class Estudiante(Boleto):
    def precio(self):
        return 50


class VIP(Boleto):
    def precio(self):
        return 150


boleto1 = General("Cars")
boleto2 = Estudiante("Cars")
boleto3 = VIP("Cars")

print("General:", boleto1.precio())
print("Estudiante:", boleto2.precio())
print("VIP:", boleto3.precio())

total = boleto1.precio() + boleto2.precio() + boleto3.precio()

print("Total:", total)

try:
    boleto4 = Boleto("Cars")
except TypeError:
    print("No se puede crear un boleto generico")

'''EJERCICIO 5.PRESTAMO DE LIBRO'''


class Libro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponible = True


class Lector:
    def __init__(self, nombre):
        self.nombre = nombre
        self.tieneLibro = False
        self.libroPrestado = None

    def pedir_prestado(self, libro):
        if self.tieneLibro == True:
            print(self.nombre, "ya tiene un libro prestado")

        elif libro.disponible == False:
            print(libro.titulo, "no esta disponible")

        else:
            libro.disponible = False
            self.tieneLibro = True
            self.libroPrestado = libro
            print(self.nombre, "pidio", libro.titulo)

    def devolver(self):
        if self.tieneLibro == True:
            self.libroPrestado.disponible = True
            print(self.nombre, "devolvio", self.libroPrestado.titulo)
            self.tieneLibro = False
            self.libroPrestado = None


libro1 = Libro("Pedro Paramo", "Juan Rulfo")
libro2 = Libro("Rayuela", "Julio Cortazar")

lector1 = Lector("Ana")
lector2 = Lector("Luis")

lector1.pedir_prestado(libro1)
lector2.pedir_prestado(libro1)
lector1.pedir_prestado(libro2)
lector1.devolver()
lector2.pedir_prestado(libro1)





