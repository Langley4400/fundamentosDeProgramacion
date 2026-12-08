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
