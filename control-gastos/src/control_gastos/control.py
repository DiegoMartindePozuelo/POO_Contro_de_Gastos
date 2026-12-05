from control_gastos.gasto import Gasto


class ControlGastos:
    def __init__(self, presupuesto: float) -> None:
        self.presupuesto = presupuesto
        self._gastos: list[Gasto] = []

    @property
    def presupuesto(self) -> float:
        return self._presupuesto

    @presupuesto.setter
    def presupuesto(self, nuevo_presupuesto: float) -> None:
        if isinstance(nuevo_presupuesto, bool) or not isinstance(nuevo_presupuesto, (int, float)):
            raise ValueError("El presupuesto debe ser un número")

        if nuevo_presupuesto <= 0:
            raise ValueError("El presupuesto debe ser mayor que cero")

        self._presupuesto = nuevo_presupuesto

    def añadir(self, gasto: Gasto) -> None:
        if not isinstance(gasto, Gasto):
            raise ValueError("Solo se pueden añadir objetos Gasto")

        self._gastos.append(gasto)

    @property
    def total_gastado(self) -> float:
        return sum(gasto.cantidad for gasto in self._gastos)

    @property
    def restante(self) -> float:
        return self.presupuesto - self.total_gastado

    @property
    def excedido(self) -> bool:
        return self.restante < 0

    def __len__(self) -> int:
        return len(self._gastos)

    def __iter__(self):
        return iter(self._gastos)

    def __contains__(self, gasto: object) -> bool:
        return gasto in self._gastos

    def mayor_gasto(self) -> Gasto | None:
        if not self._gastos:
            return None

        return max(self._gastos)

    def gastos_por_categoria(self) -> dict[str, float]:
        totales: dict[str, float] = {}
        for gasto in self._gastos:
            totales[gasto.categoria] = totales.get(gasto.categoria, 0) + gasto.cantidad

        return totales

    def __str__(self) -> str:
        return (
            f"Presupuesto: {self.presupuesto:.2f} €"
            f" | Gastado: {self.total_gastado:.2f} €"
            f" | Restante: {self.restante:.2f} €"
        )
