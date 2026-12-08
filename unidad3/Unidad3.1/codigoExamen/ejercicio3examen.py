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


cocinero1 = Cocinero("Luis", "$12,000", "chilaquiles")
cajero1 = Cajero("Ana", "$10,000", 2)

cocinero1.presentarse()
cocinero1.cocinar()

cajero1.presentarse()
cajero1.cobrar("$250")