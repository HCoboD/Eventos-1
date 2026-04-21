#Prueba del ultimo patron de esta entrega ya acabo porfiiiin
from events.composite import SingleService, ServicePackage


def test_composite_service_ids_recursivo():
    basico = ServicePackage("Basico")
    basico.add(SingleService(1, "Catering"))

    premium = ServicePackage("Premium")
    premium.add(basico)
    premium.add(SingleService(2, "Seguridad"))

    assert premium.service_ids() == [1, 2]


def test_composite_elimina_ids_duplicados_manteniendo_orden():
    p = ServicePackage("Pack")
    p.add(SingleService(1, "A"))
    p.add(SingleService(2, "B"))
    p.add(SingleService(1, "A repetido"))

    assert p.service_ids() == [1, 2]
