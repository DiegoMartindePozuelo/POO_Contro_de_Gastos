import pytest

from control_gastos.gasto import Gasto


def test_gasto_se_crea_con_sus_datos():
    gasto = Gasto("Café", 1.5, "comida")

    assert gasto.concepto == "Café"
    assert gasto.cantidad == 1.5
    assert gasto.categoria == "comida"


def test_categoria_por_defecto_es_otros():
    assert Gasto("Regalo", 20).categoria == "otros"


def test_concepto_elimina_espacios_exteriores():
    assert Gasto("  Café  ", 1.5).concepto == "Café"


@pytest.mark.parametrize("concepto", ["", "   ", 25, None])
def test_concepto_no_valido(concepto):
    with pytest.raises(ValueError):
        Gasto(concepto, 10)


@pytest.mark.parametrize("cantidad", [0, -5, "diez", None, True])
def test_cantidad_no_valida(cantidad):
    with pytest.raises(ValueError):
        Gasto("Café", cantidad)


def test_categoria_se_normaliza():
    assert Gasto("Café", 1.5, "  COMIDA ").categoria == "comida"


def test_categoria_desconocida_se_rechaza():
    with pytest.raises(ValueError):
        Gasto("Café", 1.5, "banana")


def test_validacion_tambien_al_modificar():
    gasto = Gasto("Café", 1.5)

    with pytest.raises(ValueError):
        gasto.cantidad = -3


def test_cantidad_minima_positiva():
    assert Gasto("Propina", 0.01).cantidad == 0.01


def test_str_es_legible():
    assert str(Gasto("Café", 1.5, "comida")) == "Café: 1.50 € (comida)"


def test_repr_es_tecnico():
    assert repr(Gasto("Café", 1.5, "comida")) == "Gasto('Café', 1.5, 'comida')"


def test_gastos_con_mismos_datos_son_iguales():
    assert Gasto("Café", 1.5, "comida") == Gasto("Café", 1.5, "comida")


def test_gastos_con_distinta_cantidad_no_son_iguales():
    assert Gasto("Café", 1.5, "comida") != Gasto("Café", 2, "comida")


def test_gastos_iguales_no_se_duplican_en_un_set():
    assert len({Gasto("Café", 1.5, "comida"), Gasto("Café", 1.5, "comida")}) == 1


def test_gastos_se_ordenan_por_cantidad():
    gastos = [Gasto("A", 30), Gasto("B", 5), Gasto("C", 12)]

    assert [g.concepto for g in sorted(gastos)] == ["B", "C", "A"]