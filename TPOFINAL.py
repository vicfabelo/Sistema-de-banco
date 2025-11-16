#-------------------------------------------------------------------
#MODULOS
import datetime
import re
import json
#-------------------------------------------------------------------
# FUNCIONES
def agregar_cliente():
    """FUNCION QUE PERMITE AL USUARIO INGRESAR NUEVO CLIENTE
    par- None
    """
    nuevo_id = max(clientes.keys()) + 1  # genera un nuevo ID
    
    dni = input("Ingrese DNI (8 dígitos): ")
    while len(dni) != 8 or not dni.isdigit(): 
        dni = input("Error, ingrese DNI válido (8 dígitos): ")
    dni = int(dni)  

    nombre = input("Ingrese nombre completo: ")

    email = input("Ingrese email: ").strip()
    while not patron_email.fullmatch(email):
        email = input("Email inválido. Intente nuevamente: ").strip()

    cuenta = input("Ingrese tipo de cuenta (Caja De Ahorro / Cuenta Corriente): ").title()
    while cuenta not in tipos_cuenta_validos:
        cuenta = input("Error, ingrese tipo de cuenta válido: ").title() 
    
    
    saldo = input("Ingrese su saldo (entero positivo): ") 
    while not saldo.isdigit() or int(saldo) <= 0:
        saldo = input("Error. Ingrese un entero positivo: ")
    saldo = int(saldo)


    fecha_valida = False 
    while fecha_valida == False:
        fecha = input("Ingrese fecha de apertura (DD/MM/YYYY): ")
        try:
            fecha_convertida = datetime.datetime.strptime(fecha, "%d/%m/%Y")
            fecha_valida = True  
        except:
            print("Formato incorrecto o fecha inexistente. Intente nuevamente (DD/MM/YYYY).")

    prestamo = input("¿Tiene préstamo? (Si/No): ").capitalize()
    while prestamo not in prestamo_valido:
        prestamo = input("Error, responda Si o No: ").capitalize() 

    clientes[nuevo_id] = { 
        "DNI": dni,
        "nombre": nombre,
        "email": email,
        "tipo_cuenta": cuenta,
        "saldo": saldo,
        "fecha_apertura": fecha,
        "tiene_prestamo": prestamo
    }

    print("✅ Cliente agregado correctamente.")
    archivo_json(clientes)

def mostrar_clientes(clientes):
    """FUNCION PARA MOSTRAR CLIENTES SEGUN LO QUE DESEA EL USUARIO
    par = diccionario clientes
    1 PARA MOSTRAR EL LISTADO COMPLETO
    2 PARA MOSTRAR SEGUN EL ID QUE INDIQUE """
    
    opcion_listado = int(input("Ingrese una opción (1: listado completo, 2: cliente en específico): "))

    while opcion_listado != 1 and opcion_listado != 2:
        opcion_listado = int(input("Opción inválida. Ingrese 1 o 2: "))

    if opcion_listado == 1:
    
        print("Listado completo de clientes:")

        lista = [clientes[id_cliente] for id_cliente in clientes] #lista por compresion
        for cliente in lista:
            print(f"Nombre: {cliente['nombre']}")
            print(f"DNI: {cliente['DNI']}")
            print(f"Email: {cliente['email']}")
            print(f"Tipo de cuenta: {cliente['tipo_cuenta']}")
            print(f"Saldo: ${cliente['saldo']}")
            print(f"Fecha de apertura: {cliente['fecha_apertura']}")
            print(f"Tiene préstamo: {cliente['tiene_prestamo']}")
            print("------------------------------------")
    else:
        try:
            opcion_cliente = int(input("Ingrese el ID del cliente: "))
            print(clientes[opcion_cliente])
        except (ValueError,KeyError):
            print("ID inválido o inexistente. Intente nuevamente.")


def eliminar_cliente():
    """
    Elimina un cliente del diccionario clientes según su ID.
    Sin usar try/except: valida antes de eliminar.
    """
    id_clienteEliminado = int(input("Ingrese el ID del cliente a eliminar: "))
    while id_clienteEliminado not in clientes:
        print("El cliente con ese ID no existe.")
        id_clienteEliminado = int(input("Ingrese nuevamente el ID del cliente a eliminar: "))

    cliente = clientes.pop(id_clienteEliminado)
    print(f"Cliente '{cliente['nombre']}' eliminado correctamente.")
    archivo_json(clientes)


def realizar_transaccion(clientes,id_cliente_t):
    """
    Permite realizar un depósito o extracción en la cuenta de un cliente.
    Guarda los valores actualizados en el archivo JSON (clientes.json)
    Guarda los valores para mostrar el registro de transacciones
    Error de visual studio no me tomaba la pregunta inicial por esa razon esta en el codigo del menu
    """
    while id_cliente_t not in clientes:
        print("El cliente con ese ID no existe.")
        id_cliente_t = int(input("Ingrese nuevamente el ID del cliente: "))
    print(f"\nCliente: {clientes[id_cliente_t]['nombre']} | Saldo actual: ${clientes[id_cliente_t]['saldo']}")

    print("\n--- Tipos de transacción ---")
    print("1. Depósito")
    print("2. Extracción")


    opcion_menu2 = input("Seleccione el tipo de transacción (1 o 2): ")
    while opcion_menu2 != "1" and opcion_menu2 != "2":
        opcion_menu2 = input("Opción inválida. Seleccione 1 (Depósito) o 2 (Extracción): ")

    monto_ingresado = input("Ingrese el monto (entero positivo): ")
    while not monto_ingresado.isdigit() or int(monto_ingresado) <= 0:
        monto_ingresado = input("Error. Ingrese un entero positivo: ")
    monto_ingresado = int(monto_ingresado)

    if opcion_menu2 == "1":
        clientes[id_cliente_t]["saldo"] += monto_ingresado
        print(f"Depósito realizado. Nuevo saldo: ${clientes[id_cliente_t]['saldo']}")
    elif opcion_menu2 == "2":
        if monto_ingresado > clientes[id_cliente_t]["saldo"]:
            print("Saldo insuficiente para realizar la extracción.")
        else:
            clientes[id_cliente_t]["saldo"] -= monto_ingresado
            print(f"Extracción realizada. Nuevo saldo: ${clientes[id_cliente_t]['saldo']}")

    archivo_json(clientes)
    registrar_transaccion(
    id_cliente_t,
    clientes[id_cliente_t]["nombre"],
    "Depósito" if opcion_menu2 == "1" else "Extracción",
    monto_ingresado,
    clientes[id_cliente_t]["saldo"])

def archivo_json(clientes):
    """Guarda el diccionario clientes en un archivo JSON."""
    try:
        with open("clientes.json", mode="w", encoding="utf-8") as archivo_clientes:
            json.dump(clientes, archivo_clientes, indent=4)
    except Exception as e:
        print(f" Error al guardar el archivo: {e}")

def consultar_archivo():
    """Lee el archivo JSON convirtiendolo directamente a un diccionario
    para mostrar el resumen que solo muestram nombre, ID, tipo de cuenta y saldo"""
    try:
        with open("clientes.json", "r", encoding="utf-8") as archivo_clientes:
            diccionario = json.load(archivo_clientes)

        print("\n--- RESUMEN DE CLIENTES ---")
        for id_cliente, datos in diccionario.items():
            print(f"{id_cliente}. {datos['nombre']} | {datos['tipo_cuenta']} | Saldo: ${datos['saldo']}")
    except:
        print("No se pudo leer el archivo JSON.")


def registrar_transaccion(id_cliente, nombre, tipo, monto, saldo):
    """Registra cada transacción en un archivo TXT."""
    try:
        with open("transacciones.txt", "a", encoding="utf-8") as archivo:
            archivo.write(f"{datetime.datetime.now():%d/%m/%Y %H:%M} | ID:{id_cliente} | {nombre} | {tipo} ${monto} | Saldo: ${saldo}\n")
    except:
        print("Ocurrio un error")


def leer_transacciones():
    """Muestra el registro de transacciones."""
    try:
        with open("transacciones.txt", "r", encoding="utf-8") as archivo:
            contenido = archivo.read()
            if len(contenido) == 0:
                print("No hay transacciones registradas.")
            else:
                print("\n--- REGISTRO DE TRANSACCIONES ---")
                print(contenido)
    except FileNotFoundError:
        print("El archivo de transacciones no existe.")
    except Exception as e:
        print(f"Ocurrió un error: {e}")

def reporte_tipos_cuenta():
    """
    Muestra un reporte matricial de cuántas cuentas hay de cada tipo.
    Columnas: Caja De Ahorro | Cuenta Corriente | TOTAL
    Fila: Cantidad
    """
    caja_ahorro = 0
    cuenta_corriente = 0

    for datos in clientes.values():
        if datos["tipo_cuenta"] == "Caja De Ahorro":
            caja_ahorro += 1
        elif datos["tipo_cuenta"] == "Cuenta Corriente":
            cuenta_corriente += 1

    total = caja_ahorro + cuenta_corriente

    print("\n------ REPORTE MATRICIAL DE TIPOS DE CUENTA -------")
    print("\tCaja De Ahorro\tCuenta Corriente\tTOTAL")
    print(f"Cantidad\t{caja_ahorro}\t\t{cuenta_corriente}\t\t{total}")


def reporte_transacciones():
    """
    Muestra un reporte matricial de cuántas transacciones se hicieron
    de cada tipo (Depósito / Extracción).
    Columnas: Depósitos | Extracciones | TOTAL
    Fila: Cantidad
    """
    depositos = 0
    extracciones = 0

    try:
        with open("transacciones.txt", "r", encoding="utf-8") as archivo:
            for linea in archivo:
                if "Depósito" in linea:
                    depositos += 1
                elif "Extracción" in linea:
                    extracciones += 1

        total = depositos + extracciones

        if total == 0:
            print("No hay transacciones registradas para el reporte.")
        else:
            print("\n--- REPORTE MATRICIAL DE TRANSACCIONES ---")
            print("\tDepósitos\tExtracciones\tTOTAL")
            print(f"Cantidad\t{depositos}\t\t{extracciones}\t\t{total}")

    except FileNotFoundError:
        print("El archivo de transacciones no existe. Aún no hay operaciones registradas.")
    except Exception as e:
        print(f"Ocurrió un error al leer el archivo de transacciones: {e}")


def menu_gestion_clientes():
    while True:
            print("\n--- GESTIÓN DE CLIENTES ---")
            print("[1] Ingresar cliente")
            print("[2] Ver listado")
            print("[3] Eliminar cliente")
            print("[4] Realizar transacción")
            print("[0] Volver al menú principal")

            opcion = input("Seleccione una opción: ")
            if opcion == "0":
                break
            elif opcion == "1":
                agregar_cliente()
            elif opcion == "2":
                mostrar_clientes(clientes)
            elif opcion == "3":
                eliminar_cliente()
            elif opcion == "4":
                id_cliente_t = int(input("Ingrese el ID del cliente: "))
                realizar_transaccion(clientes,id_cliente_t)
            else:
                print("Opción inválida.")    
#-------------------------------------------------------------------
#DICCIONARIOS PRE CARGADOS
clientes = {
    1: {
        "DNI": 34781290,
        "nombre": "Victoria Vásquez",
        "email": "victoria.vasquez@mail.com",
        "tipo_cuenta": "Caja De Ahorro",
        "saldo": 1000,
        "fecha_apertura": "10/03/2022",
        "tiene_prestamo": "No"
    },
    2: {
        "DNI": 40234567,
        "nombre": "Martín López",
        "email": "martin.lopez@dominio.com",
        "tipo_cuenta": "Cuenta Corriente",
        "saldo": 25000,
        "fecha_apertura": "02/07/2019",
        "tiene_prestamo": "Si"
    },
    3: {
        "DNI": 28900123,
        "nombre": "Carla Fernández",
        "email": "carla.fernandez@correo.com",
        "tipo_cuenta": "Caja De Ahorro",
        "saldo": 500,
        "fecha_apertura": "15/01/2021",
        "tiene_prestamo": "No"
    },
    4: {
        "DNI": 37500999,
        "nombre": "Sofía Martínez",
        "email": "sofia.martinez@dominio.org",
        "tipo_cuenta": "Cuenta Corriente",
        "saldo": 7800,
        "fecha_apertura": "20/05/2023",
        "tiene_prestamo": "Si"
    },
    5: {
        "DNI": 41567890,
        "nombre": "Diego Ramírez",
        "email": "diego.ramirez@mail.com",
        "tipo_cuenta": "Caja De Ahorro",
        "saldo": 12000,
        "fecha_apertura": "15/01/2021",
        "tiene_prestamo": "No"
    }
}
# GUARDAR el diccionario clientes en JSON al iniciar el programa
archivo_json(clientes)
#----------------------------------------------------------------------------------------------
# CUERPO PRINCIPAL
patron_email = re.compile(r"^[\w\.-]+@[\w\.-]+\.\w{2,}$")
tipos_cuenta_validos=("Cuenta Corriente", "Caja De Ahorro") 
prestamo_valido=("Si", "No")

def main():
    while True:
        print("\n==============================")
        print("MENÚ PRINCIPAL DEL SISTEMA") 
        print("==============================")
        print("[1] Gestión de clientes") # Muestra todas las opciones de "Gestión del Cliente"
        print("[2] Resumen de clientes") 
        print("[3] Registro de transacciones") 
        print("[4] Reporte de transacciones") 
        print("[5] Reporte de tipos de cuentas") 
        print("[0] Salir")
        print("==============================")

        opcion = input("Seleccione una opción: ")

        if opcion == "0":
            print("Saliendo del programa...")
            break
        elif opcion == "1":
            menu_gestion_clientes()
        elif opcion == "2":
            consultar_archivo()
        elif opcion == "3":
            leer_transacciones()
        elif opcion == "4":
            reporte_transacciones()
        elif opcion == "5":
            reporte_tipos_cuenta()
        else:
            print("Opción inválida. Intente nuevamente.")
main()
