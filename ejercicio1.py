def leer_opcion():
    opcionValida = False
    opcionSeleccionada = 0

    while not opcionValida:
        try:
            numeroIngresado = int(input("Ingrese opción: "))
            if 1 <= numeroIngresado <= 6:
                opcionSeleccionada = numeroIngresado
                opcionValida = True
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

    return opcionSeleccionada


def buscar_codigo(diccionarioConsulta, codigoBuscado):
    codigoEncontrado = False
    for claveActual in diccionarioConsulta:
        if claveActual == codigoBuscado:
            codigoEncontrado = True
    return codigoEncontrado


def unidades_categoria(herramientasCatalogo, bodegaStock, categoriaBuscada):
    totalUnidades = 0
    categoriaNormalizada = categoriaBuscada.strip().lower()

    for codigoActual in herramientasCatalogo:
        datosHerramienta = herramientasCatalogo[codigoActual]
        categoriaActual = datosHerramienta[1].lower()
        if categoriaActual == categoriaNormalizada:
            unidadesActuales = bodegaStock[codigoActual][1]
            totalUnidades = totalUnidades + unidadesActuales

    print(f"El total de unidades disponibles es: {totalUnidades}")


def busqueda_precio(herramientasCatalogo, bodegaStock, precioMinimo, precioMaximo):
    herramientasEncontradas = []

    for codigoActual in bodegaStock:
        precioActual = bodegaStock[codigoActual][0]
        unidadesActuales = bodegaStock[codigoActual][1]
        if precioMinimo <= precioActual <= precioMaximo and unidadesActuales != 0:
            nombreActual = herramientasCatalogo[codigoActual][0]
            textoResultado = f"{nombreActual}--{codigoActual}"
            herramientasEncontradas.append(textoResultado)

    if len(herramientasEncontradas) == 0:
        print("No hay herramientas en ese rango de precios.")
    else:
        herramientasEncontradas.sort()
        print(f"Las herramientas encontradas son: {herramientasEncontradas}")


def actualizar_precio(bodegaStock, codigoBuscado, nuevoPrecio):
    existeCodigo = buscar_codigo(bodegaStock, codigoBuscado)
    if existeCodigo:
        bodegaStock[codigoBuscado][0] = nuevoPrecio
        return True
    return False


def validar_codigo(codigoIngresado):
    return codigoIngresado.strip() != ""


def validar_nombre(nombreIngresado):
    return nombreIngresado.strip() != ""


def validar_categoria(categoriaIngresada):
    return categoriaIngresada.strip() != ""


def validar_subcategoria(subcategoriaIngresada):
    return subcategoriaIngresada.strip() != ""


def validar_marca(marcaIngresada):
    return marcaIngresada.strip() != ""


def validar_pais_origen(paisOrigen):
    return paisOrigen.strip() != ""


def validar_es_electrica(respuestaElectrica):
    respuestaLimpia = respuestaElectrica.strip().lower()
    return respuestaLimpia == "s" or respuestaLimpia == "n"


def validar_precio(precioIngresado):
    return precioIngresado > 0


def validar_unidades(unidadesIngresadas):
    return unidadesIngresadas >= 0


def agregar_herramienta(
    herramientasCatalogo,
    bodegaStock,
    codigoHerramienta,
    nombreHerramienta,
    categoriaHerramienta,
    subcategoriaHerramienta,
    marcaHerramienta,
    paisOrigen,
    esElectrica,
    precioHerramienta,
    unidadesHerramienta
):
    existeEnCatalogo = buscar_codigo(herramientasCatalogo, codigoHerramienta)
    if existeEnCatalogo:
        return False

    herramientasCatalogo[codigoHerramienta] = [
        nombreHerramienta,
        categoriaHerramienta,
        subcategoriaHerramienta,
        marcaHerramienta,
        paisOrigen,
        esElectrica
    ]
    bodegaStock[codigoHerramienta] = [precioHerramienta, unidadesHerramienta]
    return True


def eliminar_herramienta(herramientasCatalogo, bodegaStock, codigoBuscado):
    existeCodigo = buscar_codigo(herramientasCatalogo, codigoBuscado)
    if existeCodigo:
        del herramientasCatalogo[codigoBuscado]
        del bodegaStock[codigoBuscado]
        return True
    return False


def programa_principal():
    herramientasCatalogo = {
        'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
        'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
        'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
        'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
        'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
        'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True]
    }

    bodegaStock = {
        'H001': [89990, 8],
        'H002': [12990, 15],
        'H003': [149990, 3],
        'H004': [199990, 0],
        'H005': [34990, 6],
        'H006': [79990, 4]
    }

    programaActivo = True

    while programaActivo:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Unidades por categoría")
        print("2. Búsqueda de herramientas por rango de precio")
        print("3. Actualizar precio de herramienta")
        print("4. Agregar herramienta")
        print("5. Eliminar herramienta")
        print("6. Salir")
        print("=====================================")

        opcionMenu = leer_opcion()

        match opcionMenu:
            case 1:
                categoriaBuscada = input("Ingrese categoría a consultar: ")
                unidades_categoria(herramientasCatalogo, bodegaStock, categoriaBuscada)

            case 2:
                rangoValido = False
                precioMinimo = 0
                precioMaximo = 0

                while not rangoValido:
                    try:
                        precioMinimo = int(input("Ingrese precio mínimo: "))
                        precioMaximo = int(input("Ingrese precio máximo: "))
                        if precioMinimo < 0 or precioMaximo < 0 or precioMinimo > precioMaximo:
                            print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
                        else:
                            rangoValido = True
                    except ValueError:
                        print("Debe ingresar valores enteros")

                busqueda_precio(herramientasCatalogo, bodegaStock, precioMinimo, precioMaximo)

            case 3:
                continuarActualizando = "s"
                while continuarActualizando == "s":
                    codigoIngresado = input("Ingrese código de la herramienta: ").strip().upper()

                    precioValido = False
                    nuevoPrecio = 0
                    while not precioValido:
                        try:
                            nuevoPrecio = int(input("Ingrese nuevo precio: "))
                            if nuevoPrecio > 0:
                                precioValido = True
                            else:
                                print("El precio debe ser un número entero mayor que cero")
                        except ValueError:
                            print("Debe ingresar valores enteros")

                    fueActualizado = actualizar_precio(bodegaStock, codigoIngresado, nuevoPrecio)
                    if fueActualizado:
                        print("Precio actualizado")
                    else:
                        print("El código no existe")

                    respuestaValida = False
                    while not respuestaValida:
                        continuarActualizando = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                        if continuarActualizando == "s" or continuarActualizando == "n":
                            respuestaValida = True
                        else:
                            print("Debe responder 's' o 'n'")

            case 4:
                registroValido = True
                codigoIngresado = input("Ingrese código de la herramienta: ").strip().upper()
                if not validar_codigo(codigoIngresado):
                    print("El código no puede estar vacío ni contener solo espacios.")
                    registroValido = False

                nombreIngresado = ""
                if registroValido:
                    nombreIngresado = input("Ingrese nombre: ").strip()
                    if not validar_nombre(nombreIngresado):
                        print("El nombre no puede estar vacío ni contener solo espacios.")
                        registroValido = False

                categoriaIngresada = ""
                if registroValido:
                    categoriaIngresada = input("Ingrese categoría: ").strip()
                    if not validar_categoria(categoriaIngresada):
                        print("La categoría no puede estar vacía ni contener solo espacios.")
                        registroValido = False

                subcategoriaIngresada = ""
                if registroValido:
                    subcategoriaIngresada = input("Ingrese subcategoría: ").strip()
                    if not validar_subcategoria(subcategoriaIngresada):
                        print("La subcategoría no puede estar vacía ni contener solo espacios.")
                        registroValido = False

                marcaIngresada = ""
                if registroValido:
                    marcaIngresada = input("Ingrese marca: ").strip()
                    if not validar_marca(marcaIngresada):
                        print("La marca no puede estar vacía ni contener solo espacios.")
                        registroValido = False

                paisOrigen = ""
                if registroValido:
                    paisOrigen = input("Ingrese país de origen: ").strip()
                    if not validar_pais_origen(paisOrigen):
                        print("El país de origen no puede estar vacío ni contener solo espacios.")
                        registroValido = False

                valorElectrica = False
                if registroValido:
                    respuestaElectrica = input("¿Es eléctrica? (s/n): ").strip().lower()
                    if not validar_es_electrica(respuestaElectrica):
                        print("Debe ingresar 's' o 'n'.")
                        registroValido = False
                    else:
                        valorElectrica = respuestaElectrica == "s"

                precioIngresado = 0
                if registroValido:
                    try:
                        precioIngresado = int(input("Ingrese precio: "))
                        if not validar_precio(precioIngresado):
                            print("El precio debe ser un número entero mayor que cero.")
                            registroValido = False
                    except ValueError:
                        print("Debe ingresar valores enteros")
                        registroValido = False

                unidadesIngresadas = 0
                if registroValido:
                    try:
                        unidadesIngresadas = int(input("Ingrese unidades: "))
                        if not validar_unidades(unidadesIngresadas):
                            print("Las unidades deben ser un número entero mayor o igual a cero.")
                            registroValido = False
                    except ValueError:
                        print("Debe ingresar valores enteros")
                        registroValido = False

                if registroValido:
                    fueAgregada = agregar_herramienta(
                        herramientasCatalogo,
                        bodegaStock,
                        codigoIngresado,
                        nombreIngresado,
                        categoriaIngresada,
                        subcategoriaIngresada,
                        marcaIngresada,
                        paisOrigen,
                        valorElectrica,
                        precioIngresado,
                        unidadesIngresadas
                    )
                    if fueAgregada:
                        print("Herramienta agregada")
                    else:
                        print("El código ya existe")

            case 5:
                codigoIngresado = input("Ingrese código de la herramienta: ").strip().upper()
                fueEliminada = eliminar_herramienta(herramientasCatalogo, bodegaStock, codigoIngresado)
                if fueEliminada:
                    print("Herramienta eliminada")
                else:
                    print("El código no existe")

            case 6:
                programaActivo = False
                print("Programa finalizado.")

            case _:
                print("Debe seleccionar una opción válida")


programa_principal()