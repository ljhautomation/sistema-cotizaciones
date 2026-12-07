
cotizaciones = []


def registrar_cotizacion():
    print("\n--- REGISTRAR COTIZACION ---")

    numero = input("Numero de cotizacion: ")

    # Verificar que el numero no este registrado
    while True:
        repetido = False

        for cotizacion in cotizaciones:
            if cotizacion["numero"] == numero:
                repetido = True
                break

        if repetido:
            print("Error: este numero de cotizacion ya existe.")
            numero = input("Ingrese otro numero de cotizacion: ")
        else:
            break

    cliente = input("Nombre del cliente: ")

    # Validar que el monto sea un numero mayor que cero
    while True:
        try:
            monto = float(input("Monto de la cotizacion (S/.): "))

            if monto > 0:
                break
            else:
                print("Error: el monto debe ser mayor que cero.")

        except ValueError:
            print("Error: debe ingresar solamente numeros.")

    estado = "Pendiente"

    cotizacion = {
        "numero": numero,
        "cliente": cliente,
        "monto": monto,
        "estado": estado
    }

    cotizaciones.append(cotizacion)

    print("\nCotizacion registrada correctamente.")


def mostrar_cotizaciones():
    print("\n--- LISTA DE COTIZACIONES ---")

    if len(cotizaciones) == 0:
        print("No hay cotizaciones registradas.")
    else:
        for cotizacion in cotizaciones:
            print("--------------------------")
            print("Numero:", cotizacion["numero"])
            print("Cliente:", cotizacion["cliente"])
            print(f"Monto: S/. {cotizacion['monto']:.2f}")
            print("Estado:", cotizacion["estado"])


def buscar_cotizacion():
    print("\n--- BUSCAR COTIZACION ---")

    numero = input("Ingrese el numero de cotizacion: ")

    encontrado = False

    for cotizacion in cotizaciones:
        if cotizacion["numero"] == numero:
            print("\nCotizacion encontrada:")
            print("Numero:", cotizacion["numero"])
            print("Cliente:", cotizacion["cliente"])
            print(f"Monto: S/. {cotizacion['monto']:.2f}")
            print("Estado:", cotizacion["estado"])

            encontrado = True
            break

    if encontrado == False:
        print("No se encontro la cotizacion.")


def actualizar_estado():
    print("\n--- ACTUALIZAR ESTADO ---")

    numero = input("Ingrese el numero de cotizacion: ")

    encontrado = False

    for cotizacion in cotizaciones:
        if cotizacion["numero"] == numero:

            print("\nSeleccione el nuevo estado:")
            print("1. Pendiente")
            print("2. Aprobada")
            print("3. Rechazada")

            opcion = input("Seleccione una opcion: ")

            if opcion == "1":
                cotizacion["estado"] = "Pendiente"
            elif opcion == "2":
                cotizacion["estado"] = "Aprobada"
            elif opcion == "3":
                cotizacion["estado"] = "Rechazada"
            else:
                print("Opcion no valida.")
                return

            print("Estado actualizado correctamente.")

            encontrado = True
            break

    if encontrado == False:
        print("No se encontro la cotizacion.")


def mostrar_estadisticas():
    print("\n--- ESTADISTICAS DE COTIZACIONES ---")

    total = len(cotizaciones)
    pendientes = 0
    aprobadas = 0
    rechazadas = 0
    monto_total = 0

    for cotizacion in cotizaciones:

        monto_total = monto_total + cotizacion["monto"]

        if cotizacion["estado"] == "Pendiente":
            pendientes = pendientes + 1

        elif cotizacion["estado"] == "Aprobada":
            aprobadas = aprobadas + 1

        elif cotizacion["estado"] == "Rechazada":
            rechazadas = rechazadas + 1

    print("Total de cotizaciones:", total)
    print("Cotizaciones pendientes:", pendientes)
    print("Cotizaciones aprobadas:", aprobadas)
    print("Cotizaciones rechazadas:", rechazadas)
    print(f"Monto total: S/. {monto_total:.2f}")


# PROGRAMA PRINCIPAL

while True:

    print("\n===================================")
    print(" SISTEMA DE REGISTRO Y SEGUIMIENTO")
    print("          DE COTIZACIONES")
    print("===================================")
    print("Sistema desarrollado para el seguimiento comercial")
    print("\n1. Registrar cotizacion")
    print("2. Mostrar cotizaciones")
    print("3. Buscar cotizacion")
    print("4. Actualizar estado")
    print("5. Mostrar estadisticas")
    print("6. Salir")

    opcion = input("\nSeleccione una opcion: ")

    if opcion == "1":
        registrar_cotizacion()

    elif opcion == "2":
        mostrar_cotizaciones()

    elif opcion == "3":
        buscar_cotizacion()

    elif opcion == "4":
        actualizar_estado()

    elif opcion == "5":
        mostrar_estadisticas()

    elif opcion == "6":
        print("\nGracias por utilizar el sistema.")
        break

    else:
        print("\nOpcion no valida. Intente nuevamente.")
