
cotizaciones = []

opcion = ""

while opcion != "6":

    print("\n===== SISTEMA DE COTIZACIONES =====")
    print("Sistema desarrollado para el seguimiento comercial")
    print("1. Registrar cotizacion")
    print("2. Mostrar cotizaciones")
    print("3. Buscar cotizacion")
    print("4. Actualizar estado")
    print("5. Mostrar estadisticas")
    print("6. Salir")

    opcion = input("Seleccione una opcion: ")

    # 1. REGISTRAR COTIZACION
    if opcion == "1":

        print("\n--- REGISTRAR COTIZACION ---")

        numero = input("Numero de cotizacion: ")
        cliente = input("Nombre del cliente: ")

        # VALIDACION DEL MONTO
        while True:

            try:
                monto = float(input("Monto de la cotizacion: "))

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

        print("Cotizacion registrada correctamente.")

    # 2. MOSTRAR COTIZACIONES
    elif opcion == "2":

        print("\n--- LISTA DE COTIZACIONES ---")

        if len(cotizaciones) == 0:
            print("No hay cotizaciones registradas.")

        else:

            for cotizacion in cotizaciones:

                print("--------------------------")
                print("Numero:", cotizacion["numero"])
                print("Cliente:", cotizacion["cliente"])
                print("Monto: S/", cotizacion["monto"])
                print("Estado:", cotizacion["estado"])

    # 3. BUSCAR COTIZACION
    elif opcion == "3":

        print("\n--- BUSCAR COTIZACION ---")

        numero_buscar = input("Ingrese el numero de cotizacion: ")

        encontrado = False

        for cotizacion in cotizaciones:

            if cotizacion["numero"] == numero_buscar:

                print("\nCotizacion encontrada:")
                print("Numero:", cotizacion["numero"])
                print("Cliente:", cotizacion["cliente"])
                print("Monto: S/", cotizacion["monto"])
                print("Estado:", cotizacion["estado"])

                encontrado = True
                break

        if encontrado == False:
            print("No se encontro la cotizacion.")

    # 4. ACTUALIZAR ESTADO
    elif opcion == "4":

        print("\n--- ACTUALIZAR ESTADO ---")

        numero_actualizar = input("Ingrese el numero de cotizacion: ")

        encontrado = False

        for cotizacion in cotizaciones:

            if cotizacion["numero"] == numero_actualizar:

                print("Cliente:", cotizacion["cliente"])
                print("Estado actual:", cotizacion["estado"])

                print("\nSeleccione el nuevo estado:")
                print("1. Pendiente")
                print("2. Aprobada")
                print("3. Rechazada")

                nuevo_estado = input("Seleccione una opcion: ")

                if nuevo_estado == "1":
                    cotizacion["estado"] = "Pendiente"
                    print("Estado actualizado correctamente.")

                elif nuevo_estado == "2":
                    cotizacion["estado"] = "Aprobada"
                    print("Estado actualizado correctamente.")

                elif nuevo_estado == "3":
                    cotizacion["estado"] = "Rechazada"
                    print("Estado actualizado correctamente.")

                else:
                    print("Opcion incorrecta. No se modifico el estado.")

                encontrado = True
                break

        if encontrado == False:
            print("No se encontro la cotizacion.")

    # 5. MOSTRAR ESTADISTICAS
    elif opcion == "5":

        print("\n--- ESTADISTICAS DE COTIZACIONES ---")

        total_cotizaciones = len(cotizaciones)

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

        print("--------------------------")
        print("Total de cotizaciones:", total_cotizaciones)
        print("Cotizaciones pendientes:", pendientes)
        print("Cotizaciones aprobadas:", aprobadas)
        print("Cotizaciones rechazadas:", rechazadas)
        print("Monto total: S/", round(monto_total, 2))
        print("--------------------------")

    # 6. SALIR
    elif opcion == "6":

        print("Gracias por utilizar el sistema.")

    else:

        print("Opcion incorrecta.")

print("Programa finalizado.")
