import sqlite3

dataBase = "gastos.db"

def conectar ():
    return sqlite3.connect(dataBase)

def crearTabla ():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS movimientos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tipo TEXT NOT NULL,
        categoria TEXT NOT NULL,
        monto REAL NOT NULL,
        fecha TEXT NOT NULL
    )
    """)

    conexion.commit()
    conexion.close()


def agregarMovimiento (tipo,categoria,monto,fecha):

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
    INSERT INTO movimientos
    (tipo,categoria,monto,fecha)
    VALUES (?,?,?,?)
    """, (tipo,categoria,monto,fecha))

    conexion.commit()
    conexion.close()

def verMovimientos():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * From movimientos")

    datos = cursor.fetchall()

    conexion.close()

    return datos


def obtenerBalance():
    mov = verMovimientos()

    ingreso = 0
    gastos = 0

    for m in mov:
        if m[1] == "Ingreso":
            ingreso += m[3]
        elif m[1] == "Gasto":
            gastos += m[3]

    return ingreso - gastos


def buscarCategoria (categoria):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT *
        FROM movimientos
        WHERE categoria = ?
    """,(categoria,))

    datos = cursor.fetchall()

    conexion.close()

    return datos


def eliminarMovimiento(id):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(
        "DELETE FROM movimientos WHERE id = ?",
        (id,)
    )

    filas = cursor.rowcount

    conexion.commit()
    conexion.close()

    return filas


def infoMovimiento(id):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
    SELECT *
    FROM movimientos
    WHERE id = ?
    """, (id,))

    datos = cursor.fetchone()

    conexion.close()

    return datos


def editarMovTipo(id, Tipo):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(
        "UPDATE movimientos SET tipo = ? WHERE id = ?",
        (Tipo,id)
    )

    lineas = cursor.rowcount

    conexion.commit()
    conexion.close()

    return lineas

def editarMovCategoria(id, Categoria):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(
        "UPDATE movimientos SET categoria = ? WHERE id = ?",
        (Categoria,id)
    )

    lineas = cursor.rowcount

    conexion.commit()
    conexion.close()

    return lineas

def editarMovMonto(id, monto):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(
        "UPDATE movimientos SET monto = ? WHERE id = ?",
        (monto,id)
    )

    lineas = cursor.rowcount

    conexion.commit()
    conexion.close()

    return lineas


def verCategorias(tipo):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
    SELECT categoria, SUM(monto)
    FROM movimientos
    WHERE tipo = ?
    GROUP BY categoria;
    """, (tipo,))

    datos = cursor.fetchall()

    conexion.close()

    return datos


def resumenMovimientos():
    conexion = conectar()
    cursor = conexion.cursor()

    #Sumamos por tipo
    cursor.execute("""
    SELECT
        SUM(CASE WHEN tipo = 'Ingreso' THEN monto ELSE 0 END),
        SUM(CASE WHEN tipo = 'Gasto' THEN monto ELSE 0 END)
    FROM movimientos
    """)

    ingresos, gastos = cursor.fetchone()

    #Buscamos el mayor gasto
    cursor.execute("""
        SELECT categoria, SUM(monto) AS total
        FROM movimientos
        WHERE tipo = 'Gasto'
        GROUP BY categoria
        ORDER BY total DESC
        LIMIT 1
    """)

    mayor_gasto = cursor.fetchone()

    #Buscamos el mayor ingreso
    cursor.execute("""
        SELECT categoria, SUM(monto) AS total
        FROM movimientos
        WHERE tipo = 'Ingreso'
        GROUP BY categoria
        ORDER BY total DESC
        LIMIT 1
    """)

    mayor_ingreso = cursor.fetchone()

    conexion.close()

    return ingresos, gastos, ingresos - gastos, mayor_gasto, mayor_ingreso

