class materia:

    def __init__(self,nombre,maestro):
        self.nombre = nombre
        self.maestro = maestro

    def mostrar_datos(self):
        print("Materia:", self.nombre)
        print("Maestro:", self.maestro.nombre)
