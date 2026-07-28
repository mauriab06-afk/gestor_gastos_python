import matplotlib

matplotlib.use("TkAgg")

from database import verCategorias
import matplotlib.pyplot as plt

def graficaCategorias(tipo):

    datos = verCategorias(tipo)

    if not datos:
        print(f"No hay {tipo} registrados")
        return

    categorias = []

    montos = []

    for categoria, monto in datos:
        categorias.append(categoria)
        montos.append(monto)

    plt.figure(figsize=(8, 5))
    plt.bar(categorias,montos)

    plt.title(f"{tipo} por categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Monto")

    plt.tight_layout()

    plt.show()

