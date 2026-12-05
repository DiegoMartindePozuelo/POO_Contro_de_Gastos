from control_gastos.control import ControlGastos
from control_gastos.gasto import Gasto

__all__ = ["ControlGastos", "Gasto", "main"]


def main() -> None:
    from control_gastos.main import main as ejecutar_main

    ejecutar_main()
