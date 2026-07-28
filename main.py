
from database import *
from reports import *
from datetime import date

crearTabla()

while True:
    print("1. Agregar ingreso")
    print("2. Agregar gasto")
    print("3. Ver movimientos")
    print("4. Ver balance")
    print("5. Buscar por categoria")
    print("6. Eliminar movimiento")
    print("7. Modificar movimiento")
    print("8. Ver montos por categorias")
    print("9. Resumen movimientos")
    print("10. Salir")

    try:
        op = int(input("Ingresar: "))
    except ValueError:
        print("Debes ingresar un numero")
        continue

    if op == 1 :

        categoria = input("Categoria: ")

        try:
            monto = float(input("Monto: "))
        except ValueError:
            print("Debes ingresar un numero")
            continue

        agregarMovimiento("Ingreso",categoria,monto,str(date.today()))
        print("Movimiento agregado de forma exitosa")

    elif op == 2:

        categoria = input("Categoria: ")

        try:
            monto = float(input("Monto: "))
        except ValueError:
            print("Debes ingresar un numero")
            continue
        
        agregarMovimiento("Gasto",categoria,monto,str(date.today()))
        print("Movimiento agregado de forma exitosa")

    elif op == 3:

        datos = verMovimientos()
        if not datos:
            print("No hay movimientos")
        else:
            for linea in datos:
                print(
                    f"ID: {linea[0]} | " 
                    f"Tipo: {linea[1]} | "
                    f"Categoria: {linea[2]} | "
                    f"Monto: ${linea[3]:.2f} | "
                    f"Fecha: {linea[4]}")

    elif op == 4:

        balance = obtenerBalance()
        print(f"Balance: ${balance:.2f}")

    elif op == 5:

        categoria = input("Ingrese la categoria: ")
        datos = buscarCategoria(categoria)
        if not datos:
            print("No hay movimientos de esta categoria")
        else:
            for linea in datos:
                print(
                    f"ID: {linea[0]} | " 
                    f"Tipo: {linea[1]} | "
                    f"Categoria: {linea[2]} | "
                    f"Monto: ${linea[3]:.2f} | "
                    f"Fecha: {linea[4]}")

    elif op == 6:

        try:
            id = int(input("Ingrese el id del movimiento a eliminar: "))
        except ValueError:
            print("Debe ingresar un numero")
            continue
        lineas = eliminarMovimiento(id)
        if lineas:
            print("Movimiento eliminado")
        else:
            print("No existe un movimiento con ese id")

    elif op == 7:

        try:
            id = int(input("Ingrese el id del movimiento a editar: "))
        except ValueError:
            print("Debes ingresar un numero")
            continue

        datos = infoMovimiento(id)

        if not datos:
            print("Id no encontrado")
            continue

        while True:
            print(
                f"ID: {datos[0]} | " 
                f"Tipo: {datos[1]} | "
                f"Categoria: {datos[2]} | "
                f"Monto: ${datos[3]:.2f} | "
                f"Fecha: {datos[4]}")

            print("1. Editar Tipo")
            print("2. Editar categoria")
            print("3. Editar Monto")
            print("4. Cancelar")

            try: 
                opMov = int(input("Ingrese la opcion deseada: "))
            except ValueError:
                print("Debes ingresar un numero")
                continue

            if opMov == 1:

                if datos[1] == "Ingreso":
                    editarMovTipo(id,"Gasto")
                else:
                    editarMovTipo(id,"Ingreso")
                print("Tipo del movimiento actualizado")
                break

            elif opMov == 2:

                categoria = input("Ingrese la nueva categoria de este movimiento: ")
                editarMovCategoria(id,categoria)
                print("Categoria del movimiento actualizado")
                break

            elif opMov == 3:

                try:
                    monto = float(input("Ingrese el nuevo monto de este movimiento: "))
                except ValueError:
                    print("Debes ingresar un numero")
                    continue
                editarMovMonto(id,monto)
                print("Monto del movimiento actualizado")
                break

            elif opMov == 4:

                break

            else:
                print("----Opcion invalida----")

    elif op == 8:

        while True:

            print("Desea ver la categoria de: ")
            print("1. Ingreso")
            print("2. Gasto")
            print("3. Cancelar")

            try:
                opCat = int(input("Ingresar: "))
            except ValueError:
                print("Debes ingresar un numero")
                continue

            if opCat == 1:

                datos = verCategorias("Ingreso")

                if not datos:
                    print("No hay movimientos del tipo: Ingreso")
                else:
                    for linea in datos:
                        print(f"Categoria: {linea[0]} | Monto Total: ${linea[1]:.2f}")
                    graficaCategorias("Ingreso")
                break

            elif opCat == 2:

                datos = verCategorias("Gasto")

                if not datos:
                    print("No hay movimientos del tipo: Gastos")
                else:
                    for linea in datos:
                        print(f"Categoria: {linea[0]} | Monto Total: {linea[1]:.2f}")
                    graficaCategorias("Gasto")
                break

            elif opCat == 3:

                break

            else:

                print("Opcion invalida")

    elif op == 9:

        ingreso, gasto, balance, mayor_gasto, mayor_ingreso = resumenMovimientos()

        print("====Resumen====")
        print(f"Ingresos: {ingreso}")
        print(f"Gastos: {gasto}")
        print(f"Balance: {balance}")

        print("\nMayor gasto:")
        print(f"{mayor_gasto[0]} = {mayor_gasto[1]}")

        print("\nMayor ingreso:")
        print(f"{mayor_ingreso[0]} = {mayor_ingreso[1]}")
        print("===============")
        
    elif op == 10:

        print("Hasta luego")
        break

    else:

        print("---Opcion invalida---")


