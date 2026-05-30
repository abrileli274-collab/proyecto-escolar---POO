class calificaciones:

    def __init__(self,alumno,materia,calificacion):
        self.alumno = alumno
        self.materia = materia
        self.calificacion = calificacion

    def mostrar_datos(self):
        print("Alumno:", self.alumno.nombre)
        print("Materia:", self.materia.nombre)
        print("Calificacion:", self.calificacion)