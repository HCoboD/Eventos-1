#Prueba chain Entrega 2 (El .py de eventos lo he llamado validators
import pytest
from datetime import date

from core.singleton import ConfiguracionGlobal
from events.builder import EventoDraft
from events.validators import build_event_validation_chain, ValidationError


@pytest.mark.django_db
def test_chain_accepta_draft_valido():
    cfg = ConfiguracionGlobal()
    chain = build_event_validation_chain()

    draft = EventoDraft(
        nombre="Evento Perfecto",
        fecha=date(2026, 5, 1),
        asistentes_max=50,
    )

    chain.validate(draft=draft, cfg=cfg)


@pytest.mark.django_db
def test_chain_rechaza_fecha_pasada():
    cfg = ConfiguracionGlobal()
    chain = build_event_validation_chain()

    draft = EventoDraft(
        nombre="Evento Mal",
        fecha=date(2020, 1, 1),
        asistentes_max=50,
    )

    with pytest.raises(ValidationError):
        chain.validate(draft=draft, cfg=cfg)

