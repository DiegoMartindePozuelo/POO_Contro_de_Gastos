from control_gastos.control import ControlGastos
from control_gastos.gasto import Gasto


def main() -> None:
    control = ControlGastos(200)

    control.añadir(Gasto("Supermercado", 62.5, "comida"))
    control.añadir(Gasto("Abono de autobús", 30, "transporte"))
    control.añadir(Gasto("Cine", 9.5, "ocio"))
    control.añadir(Gasto("Pizza", 12, "comida"))

    print(control)
    print()

    print("Gastos ordenados de menor a mayor:")
    for gasto in sorted(control):
        print(f" - {gasto}")

    print()
    print(f"Mayor gasto: {control.mayor_gasto()}")
    print(f"Por categoría: {control.gastos_por_categoria()}")
    resultado = "Sí" if control.excedido else "No"
    print(f"¿Se ha excedido el presupuesto? {resultado}")


if __name__ == "__main__":
    main()