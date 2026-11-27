#establecemos la nota minima
nota_minima = 4.0

#es una funcion para mostrar el menu
def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("=====================================")

#funciona para leer la opcion que ingrese el usuario
def leer_opcion():
    while True:
        #ingresa una opcion del 1 al 6
        texto = input("Elija una opción (1-6): ").strip()
        #isdigit() asegura que solo hay numeros (sin letras, signos ni puntos y numeros negativos)
        if texto.isdigit() and 1 <= int(texto) <= 6:
            return int(texto)
        print("Opción inválida. Debe ingresar un número entre 1 y 6.")

#valida que el nombre no este vacio ni sea solo espacios
def validar_nombre(nombre):
    return nombre.strip() != ""

#valida que la edad sea un entero mayor que cero
def validar_edad(texto_edad):
    texto_edad = texto_edad.strip()
    return texto_edad.isdigit() and int(texto_edad) > 0

#valida que la nota sea un decimal entre 1.0 y 7.0
def validar_nota(texto_nota):
    #try/except evita que el programa se caiga si escriben letras
    try:
        nota = float(texto_nota.strip())
    except ValueError:
        return False
    return 1.0 <= nota <= 7.0

#pide los datos al usuario para agregar al estudiante
def agregar_estudiante(lista_estudiantes):
    nombre = input("Nombre del estudiante: ")
    #los mensajes de error se muestran aqui, no en las validaciones
    if not validar_nombre(nombre):
        print("Error: el nombre no puede estar vacío ni ser solo espacios.")
        return  #sale de la funcion y no registra al estudiante

    edad = input("Edad del estudiante: ")
    if not validar_edad(edad):
        print("Error: la edad debe ser un número entero mayor que cero.")
        return

    nota = input("Nota del estudiante (1.0 - 7.0): ")
    if not validar_nota(nota):
        print("Error: la nota debe ser un número decimal entre 1.0 y 7.0.")
        return

    #si los 3 datos son validos y se crea el diccionario
    estudiante = {
        "nombre": nombre.strip(),
        "edad": int(edad.strip()),
        "nota": float(nota.strip()),
        "aprobado": False,
    }
    #append agrega el diccionario al final de la lista
    lista_estudiantes.append(estudiante)
    print("Estudiante agregado correctamente.")

#busca un estudiante por nombre en la lista
def buscar_estudiante(lista_estudiantes, nombre_buscado):
    #recoge las posciones de la lista
    for posicion in range(len(lista_estudiantes)):
        if lista_estudiantes[posicion]["nombre"] == nombre_buscado:
            return posicion  #si lo encontro lo devuelve a donde esta
    #si no lo encontro lo devuelve
    return -1


#Elimina al estudiante
def eliminar_estudiante(lista_estudiantes):
    nombre = input("Nombre del estudiante a eliminar: ")
    #se ocupa el buscar_estudiante para ver si esta en la lista
    posicion = buscar_estudiante(lista_estudiantes, nombre)
    if posicion != -1:
        #saca de la lista al estudiante
        lista_estudiantes.pop(posicion)
        print("Estudiante eliminado correctamente.")
    else:
        print("El estudiante " + nombre + " no se encuentra registrado.")


#actualiza la lista de los estudiantes segun su nota
def actualizar_estados(lista_estudiantes):
    #for recorre cada diccionario de la lista
    for estudiante in lista_estudiantes:
        if estudiante["nota"] >= nota_minima:
            estudiante["aprobado"] = True
        else:
            estudiante["aprobado"] = False


#muestra los datos de un solo estudiante
def mostrar_datos(estudiante):
    print("Nombre:", estudiante["nombre"])
    print("Edad:", estudiante["edad"])
    print("Nota:", estudiante["nota"])
    if estudiante["aprobado"] == True:
        print("Estado: APROBADO")
    else:
        print("Estado: REPROBADO")


#muestra todos los estudiantes
def mostrar_estudiantes(lista_estudiantes):
    actualizar_estados(lista_estudiantes)
    print("\n=== LISTA DE ESTUDIANTES ===")
    for estudiante in lista_estudiantes:
        print()
        mostrar_datos(estudiante)
        print("********************************************")

#controla el menu Y llama a cada función
def main():
    #la lista empieza vacia
    lista_estudiantes = []
    opcion = 0

    #hace que el ciclo que se repita hasta que el usuario elija el 6
    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_estudiante(lista_estudiantes)
        elif opcion == 2:
            nombre = input("Nombre del estudiante a buscar: ")
            posicion = buscar_estudiante(lista_estudiantes, nombre)
            if posicion != -1:
                print("Estudiante encontrado en la posición", posicion)
                mostrar_datos(lista_estudiantes[posicion])
            else:
                print("El estudiante " + nombre + " no se encuentra registrado.")
        elif opcion == 3:
            eliminar_estudiante(lista_estudiantes)
        elif opcion == 4:
            actualizar_estados(lista_estudiantes)
            print("Estados actualizados correctamente.")
        elif opcion == 5:
            mostrar_estudiantes(lista_estudiantes)
        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")

#inicia el programa
main()