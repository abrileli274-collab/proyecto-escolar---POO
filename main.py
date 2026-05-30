from modulos.alumnos import alumno
from modulos.maestro import maestro
from modulos.materia import materia
from modulos.calificaciones import calificaciones

maestro1 = maestro("Carlos","Programacion")

materia1 = materia("POO",maestro1)

alumno1 = alumno("Juan","2210","4")

calificacion1 = calificaciones(alumno1,materia1,95)

print("----- ALUMNO -----")
alumno1.mostrar_datos()

print()

print("----- MAESTRO -----")
maestro1.mostrar_datos()

print()

print("----- MATERIA -----")
materia1.mostrar_datos()

print()

print("----- CALIFICACION -----")
calificacion1.mostrar_datos()