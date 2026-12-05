import pytest

from control_gastos.control import ControlGastos
from control_gastos.gasto import Gasto


@pytest.fixture
def control():
    return ControlGastos(100)


def test_control_empieza_sin_gastos(control):
    assert control.total_gastado == 0
    assert control.restante == 100


@pytest.mark.parametrize("presupuesto", [0, -50, "mucho", None])
def test_presupuesto_no_valido(presupuesto):
    with pytest.raises(ValueError):
        ControlGastos(presupuesto)


def test_solo_se_pueden_añadir_gastos(control):
    with pytest.raises(ValueError):
        control.añadir("un café")


def test_total_gastado_y_restante(control):
    control.añadir(Gasto("Cine", 10))
    control.añadir(Gasto("Cena", 15))

    assert control.total_gastado == 25
    assert control.restante == 75


def test_total_gastado_es_solo_lectura(control):
    with pytest.raises(AttributeError):
        control.total_gastado = 0


def test_restante_es_solo_lectura(control):
    with pytest.raises(AttributeError):
        control.restante = 1000


def test_no_excedido_dentro_del_presupuesto(control):
    control.añadir(Gasto("Cena", 100))

    assert control.excedido is False


def test_excedido_cuando_se_supera_el_presupuesto(control):
    control.añadir(Gasto("Viaje", 150))

    assert control.excedido is True
    assert control.restante == -50


def test_len_cuenta_los_gastos(control):
    assert len(control) == 0

    control.añadir(Gasto("Café", 2))

    assert len(control) == 1


def test_mayor_gasto(control):
    control.añadir(Gasto("Café", 2))
    control.añadir(Gasto("Cena", 40))
    control.añadir(Gasto("Cine", 10))

    assert control.mayor_gasto().concepto == "Cena"


def test_mayor_gasto_sin_gastos(control):
    assert control.mayor_gasto() is None


def test_gastos_por_categoria(control):
    control.añadir(Gasto("Pizza", 12, "comida"))
    control.añadir(Gasto("Super", 40, "comida"))
    control.añadir(Gasto("Cine", 10, "ocio"))

    assert control.gastos_por_categoria() == {"comida": 52, "ocio": 10}


def test_se_puede_recorrer_el_control(control):
    control.añadir(Gasto("Café", 2))
    control.añadir(Gasto("Cine", 10))

    assert [g.concepto for g in control] == ["Café", "Cine"]


def test_in_funciona_con_gastos_iguales(control):
    control.añadir(Gasto("Café", 2, "comida"))

    assert Gasto("Café", 2, "comida") in control
    assert Gasto("Té", 2, "comida") not in control


def test_str_resume_la_situacion(control):
    control.añadir(Gasto("Cena", 25))

    assert str(control) == "Presupuesto: 100.00 € | Gastado: 25.00 € | Restante: 75.00 €"