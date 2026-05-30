class maestro:

    def __init__(self,nombre,especialidad):
        self.nombre = nombre
        self.especialidad = especialidad

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Especialidad:", self.especialidad)