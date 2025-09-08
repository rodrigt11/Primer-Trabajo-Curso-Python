import numpy as np

def ingresar_calificaciones(nombre, calificacion):
  try:
    nombre = input('¿Qué asignatura?')
    calificacion = float(input('¿Qué calificación?'))
    if not (0<=calificacion<=10):
      calificacion = float(input('Ingrese una calificacion entre 0 y 10' ))
    lista_asignaturas = []
    lista_calificaciones = []
    lista_asignaturas.append(nombre)
    lista_calificaciones.append(calificacion)
    while True:
      pregunta = input('¿Desea seguir añadiendo asignaturas?')
      
  except TypeError:
    print('Nombre y/o calificacion no válidos')
