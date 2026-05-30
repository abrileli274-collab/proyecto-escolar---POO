class alumno:

    def __init__(self,nombre,No_control,semestre):
        self.nombre = nombre
        self.No_control = No_control
        self.semestre = semestre

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("No. control:", self.No_control)
        print("Semestre:", self.semestre)