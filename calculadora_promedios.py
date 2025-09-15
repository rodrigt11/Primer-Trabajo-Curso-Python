

#Se define la función de ingresar calificaciones y asignaturas
def ingresar_calificaciones():
  try:
    nombre = input('¿Qué asignatura?')
    calificacion = float(input('¿Qué calificación?'))
    while True:
      if not nombre:
        nombre = input('Ingrese un nombre')
      else:
        break
    while True:
      if not (0<=calificacion<=10):
        calificacion = float(input('Ingrese una calificacion entre 0 y 10' ))
      else:
        break
    lista_asignaturas = []
    lista_calificaciones = []
    lista_asignaturas.append(nombre)
    lista_calificaciones.append(calificacion)
    while True:
      pregunta = input('¿Desea seguir añadiendo asignaturas?')
      if pregunta.lower()=='si':
        nombre = input('¿Qué asignatura?')
        calificacion = float(input('¿Qué calificación?'))
        while True:
          if not (0<=calificacion<=10):
            calificacion = float(input('Ingrese una calificacion entre 0 y 10' ))
          else:
            break
        lista_asignaturas.append(nombre)
        lista_calificaciones.append(calificacion)
      elif pregunta.lower()=='no':
        break
      else:
        print('Respuesta inválida')
    return lista_asignaturas, lista_calificaciones
  except (TypeError,ValueError):
    print('Nombre y/o calificacion no válidos')
  

#Se define la funcion que calcula el promedio
def calcular_promedio(calificaciones):
  try:
    promedio = sum(calificaciones)/len(calificaciones)
    return promedio
  except ZeroDivisionError:
    print('No hay asignaturas')
  
#Se define la funcion que asigna aprobado o suspenso
def determinar_estado(calificaciones,umbral=5.0):
  indices_aprobadas = [i for i,valor in enumerate(calificaciones) if valor>=umbral]
  indices_reprobadas = [i for i,valor in enumerate(calificaciones) if valor<umbral]
  return indices_aprobadas, indices_reprobadas

#Se define la funcion que encuentra la mejor y la peor nota
def encontrar_extremos(calificaciones):
  indice_mejor_nota = calificaciones.index(max(calificaciones))
  indice_peor_nota = calificaciones.index(min(calificaciones))
  return indice_mejor_nota, indice_peor_nota

#Aquí empieza el programa principal
if __name__ == '__main__':
  asignaturas_usuario,calificaciones_usuario = ingresar_calificaciones()
  promedio_usuario = calcular_promedio(calificaciones_usuario)
  indices_aprobadas_usuario,indices_reprobadas_usuario = determinar_estado(calificaciones_usuario)
  indice_mejor_nota_usuario,indice_peor_nota_usuario = encontrar_extremos(calificaciones_usuario)
  
  resumen = [{asig: calif} for asig, calif in zip(asignaturas_usuario, calificaciones_usuario)]
  asignaturas_aprobadas = [{asignaturas_usuario[i]: calificaciones_usuario[i]} for i in indices_aprobadas_usuario]
  asignaturas_reprobadas = [{asignaturas_usuario[i]: calificaciones_usuario[i]} for i in indices_reprobadas_usuario]
  asignatura_mejor_nota = [{asignaturas_usuario[i]: calificaciones_usuario[i]} for i in indice_mejor_nota_usuario]
  asignatura_peor_nota = [{asignaturas_usuario[i]: calificaciones_usuario[i]} for i in indice_peor_nota_usuario]
  
  print(f"Los resultados del alumno son los siguientes: {resumen}. 
  Con una calificación media de {promedio_usuario}, la lista de asignaturas aprobadas es {asignaturas_aprobadas} y la de reprobadas {asignaturas_reprobadas}. 
  La asignatura con calificación más alta es {asignatura_mejor_nota} y la más baja {asignatura_peor_nota}")
  print('Tarea finalizada. ¡Hasta otra!')
  
  











  
