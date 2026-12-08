"""EJERCICIO 1. ESCRIBIR UN PROGRAMA QUE REGISTRE MASCOTAS EN UNA VETERINARIA"""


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
mascota1.presentarse()
mascota2.presentarse()

mascota1 = Mascota("Firulais", "perro", 3)
mascota2 = Mascota("Michi", "gato", 2)

mascota1.cumplir_anios()
mascota1.presentarse()
mascota2.presentarse()







