#Bridge test para funcionamiento(Parte de la entrega dos)
import pytest
from datetime import date
from django.contrib.auth import get_user_model

from events.bridge import EventView, CsvEventRenderer, JsonEventRenderer
from events.models import Evento, TipoEvento, Ubicacion


@pytest.mark.django_db
def test_csv_event_renderer_render_event_list():
    User = get_user_model()
    user = User.objects.create_user(username="Cobooo", password="1234")
    tipo = TipoEvento.objects.create(nombre="Conferencia")
    ubi = Ubicacion.objects.create(nombre="Gimnasio", direccion="Las Rozzas")

    evento = Evento.objects.create(
        organizador=user,
        nombre="Evento 1",
        tipo=tipo,
        ubicacion=ubi,
        fecha=date(2026, 5, 10),
        asistentes_max=100,
    )

    renderer = CsvEventRenderer()
    csv_text = renderer.render_event_list([evento])

    assert "id,nombre,fecha,tipo,ubicacion" in csv_text
    assert "Evento 1" in csv_text


@pytest.mark.django_db
def test_json_event_renderer_render_event_list():
    User = get_user_model()
    user = User.objects.create_user(username="Jaime", password="calvo")
    tipo = TipoEvento.objects.create(nombre="Boda")
    ubi = Ubicacion.objects.create(nombre="Campus", direccion="UAX")

    evento = Evento.objects.create(
        organizador=user,
        nombre="Evento JSON",
        tipo=tipo,
        ubicacion=ubi,
        fecha=date(2026, 6, 20),
        asistentes_max=80,
    )

    renderer = JsonEventRenderer()
    data = renderer.render_event_list([evento])

    assert isinstance(data, list)
    assert data[0]["nombre"] == "Evento JSON"


@pytest.mark.django_db
def test_event_view_uses_renderer():
    User = get_user_model()
    user = User.objects.create_user(username="Hugoo", password="x")
    tipo = TipoEvento.objects.create(nombre="Expo")
    ubi = Ubicacion.objects.create(nombre="Centro", direccion="Madrid")

    evento = Evento.objects.create(
        organizador=user,
        nombre="Evento View",
        tipo=tipo,
        ubicacion=ubi,
        fecha=date(2026, 7, 15),
        asistentes_max=120,
    )

    view = EventView(renderer=CsvEventRenderer())
    result = view.present_event_list([evento])

    assert "Evento View" in result
