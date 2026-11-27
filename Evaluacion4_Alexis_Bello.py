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