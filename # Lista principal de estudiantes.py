# Lista principal de estudiantes
estudiantes = []

#=======================
# FUNCIONES DE VALIDACION
#=======================

def validar_nombre(nombre):
    return nombre.strip() != ""

def validar_edad(edad):
    return edad > 0

def validar_nota(nota):
    return nota > 0

#==================
# FUNCIONES DEL MENU
#==================

def mostrar_menu():
    print("\n=======MENU PRINCIPAL=======")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estado")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("==============================")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Seleccione una opcion (1-6): "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe ingresar una opcion entre 1 y 6")
        except ValueError:
            print("Error: Debe ingresar un numero entero valido")

#=====================
# FUNCIONES ESTUDIANTES
#=====================

def agregar_estudiante(lista):
    nombre = input("Ingrese nombre: ")

    if not validar_nombre(nombre):
        print("Error: El nombre no puede estar vacio")
        return

    try:
        edad = int(input("Ingrese edad: "))
        if not validar_edad(edad):
            print("Error: Edad invalida")
            return
    except ValueError:
        print("Error: Debe ingresar un numero")
        return

    try:
        nota = float(input("Ingrese nota: "))
        if nota < 1 or nota > 7:
            print("Error: Nota invalida")
            return
    except ValueError:
        print("Error: Debe ingresar un numero")
        return

    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "nota": nota,
        "aprobado": False
    }

    lista.append(estudiante)
    print("Estudiante agregado correctamente")


def buscar_estudiante(lista, nombre):
    for i in range(len(lista)):
        if lista[i]["nombre"] == nombre:
            return i
    return -1


def eliminar_estudiante(lista):
    nombre = input("Ingrese nombre a eliminar: ")

    pos = buscar_estudiante(lista, nombre)

    if pos != -1:
        lista.pop(pos)
        print("Estudiante eliminado correctamente")
    else:
        print("El estudiante no existe")


def actualizar_estado(lista):
    for e in lista:
        if e["nota"] >= 4:
            e["aprobado"] = True
        else:
            e["aprobado"] = False


def mostrar_estudiantes(lista):
    actualizar_estado(lista)

    if len(lista) == 0:
        print("No hay estudiantes registrados")
        return

    print("\n=== LISTA DE ESTUDIANTES ===")

    for e in lista:
        if e["aprobado"]:
            estado = "APROBADO"
        else:
            estado = "REPROBADO"

        print("Nombre:", e["nombre"])
        print("Edad:", e["edad"])
        print("Nota:", e["nota"])
        print("Estado:", estado)
        print("************************")


#==================
# PROGRAMA PRINCIPAL
#==================

while True:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        agregar_estudiante(estudiantes)

    elif opcion == 2:
        nombre = input("Ingrese nombre a buscar: ")
        pos = buscar_estudiante(estudiantes, nombre)

        if pos != -1:
            print(estudiantes[pos])
        else:
            print("No encontrado")

    elif opcion == 3:
        eliminar_estudiante(estudiantes)

    elif opcion == 4:
        actualizar_estado(estudiantes)
        print("Estado actualizado")

    elif opcion == 5:
        mostrar_estudiantes(estudiantes)

    elif opcion == 6:
        print("Gracias por usar el sistema hasta luego")
        
        