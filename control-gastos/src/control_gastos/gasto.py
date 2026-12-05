
CATEGORIAS_VALIDAS = ("comida", "transporte", "ocio", "hogar", "otros")


class Gasto:
    def __init__(self, concepto: str, cantidad: float, categoria: str = "otros") -> None:
        self.concepto = concepto
        self.cantidad = cantidad
        self.categoria = categoria

    @property
    def concepto(self) -> str:
        return self._concepto

    @concepto.setter
    def concepto(self, nuevo_concepto: str) -> None:
        if not isinstance(nuevo_concepto, str):
            raise ValueError("El concepto debe ser una cadena de texto")

        if not nuevo_concepto.strip():
            raise ValueError("El concepto no puede estar vacío")

        self._concepto = nuevo_concepto.strip()

    @property
    def cantidad(self) -> float:
        return self._cantidad

    @cantidad.setter
    def cantidad(self, nueva_cantidad: float) -> None:
        if isinstance(nueva_cantidad, bool) or not isinstance(nueva_cantidad, (int, float)):
            raise ValueError("La cantidad debe ser un número")

        if nueva_cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero")

        self._cantidad = nueva_cantidad

    @property
    def categoria(self) -> str:
        return self._categoria

    @categoria.setter
    def categoria(self, nueva_categoria: str) -> None:
        if not isinstance(nueva_categoria, str):
            raise ValueError("La categoría debe ser una cadena de texto")

        categoria_normalizada = nueva_categoria.strip().lower()
        if categoria_normalizada not in CATEGORIAS_VALIDAS:
            raise ValueError("La categoría no está entre las categorías válidas")

        self._categoria = categoria_normalizada

    def __str__(self) -> str:
        return f"{self.concepto}: {self.cantidad:.2f} € ({self.categoria})"

    def __repr__(self) -> str:
        return f"Gasto({self.concepto!r}, {self.cantidad!r}, {self.categoria!r})"

    def __eq__(self, otro: object) -> bool:
        if not isinstance(otro, Gasto):
            return NotImplemented

        return (
            self.concepto == otro.concepto
            and self.cantidad == otro.cantidad
            and self.categoria == otro.categoria
        )

    def __hash__(self) -> int:
        return hash((self.concepto, self.cantidad, self.categoria))

    def __lt__(self, otro: object) -> bool:
        if not isinstance(otro, Gasto):
            return NotImplemented

        return self.cantidad < otro.cantidad