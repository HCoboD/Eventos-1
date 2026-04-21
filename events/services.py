from __future__ import annotations
from django.db import transaction
from core.singleton import ConfiguracionGlobal#Ajustes generales del sistema
from .adapter import (
    CateringAdapter,
    ExternalCateringAPI,
    ExternalPaymentGateway,
    ExternalStreamingService,
    PaymentAdapter,
    StreamingAdapter,
)
from .builder import EventoDraft#Importa el borrador que hice en el builder antes
from .models import Evento, ConfiguracionEvento#Trae las taablas para guardar el evento y us luces/sonidos
from .validators import build_event_validation_chain #En esta segunda entrega he añadido este import


class EventoService:
    #Crea eventos reales en la BD
    @transaction.atomic #esto si he entendido bien se encarga de que si algo sale mal no guarde nada
    def crear_desde_draft(self, *, organizador_id: int, draft: EventoDraft) -> Evento:
        cfg_manager = ConfiguracionGlobal()
        cfg = cfg_manager.get()               #Llama la s reglas generales de la empresa


        #Del validador
        #Prepara para analizar y hace una revision completa.
        chain = build_event_validation_chain()
        chain.validate(draft=draft, cfg=cfg_manager)


        asistentes_max = min(draft.asistentes_max, cfg.max_asistentes)#no puede superar el max

        # Integra adapters en flujo real sin tocar el esquema de BD.
        servicios_adicionales = self._run_external_integrations(
            nombre_evento=draft.nombre,
            asistentes_max=asistentes_max,
            catering=draft.catering,
            streaming=draft.streaming,
            servicios_adicionales=draft.servicios_adicionales,
        )

        #Para guardar datos basicos
        evento = Evento.objects.create(
            organizador_id=organizador_id,
            nombre=draft.nombre,
            tipo_id=draft.tipo_id,
            ubicacion_id=draft.ubicacion_id,
            fecha=draft.fecha,
            asistentes_max=asistentes_max,
        )


        #Lo une con la lista de servicios contratadpos
        if draft.servicio_ids:
            evento.servicios.set(draft.servicio_ids)

        # OneToOne config
        ConfiguracionEvento.objects.create(
            evento=evento,
            catering=draft.catering,
            escenario=draft.escenario,
            iluminacion=draft.iluminacion,
            seguridad=draft.seguridad,
            streaming=draft.streaming,
            decoracion=draft.decoracion,
            servicios_adicionales=servicios_adicionales,
        )

        return evento

    def _run_external_integrations(
        self,
        *,
        nombre_evento: str,
        asistentes_max: int,
        catering: bool,
        streaming: bool,
        servicios_adicionales: str,
    ) -> str:
        notes: list[str] = []

        if catering:
            quote = CateringAdapter(ExternalCateringAPI()).quote(asistentes_max)
            paid = PaymentAdapter(ExternalPaymentGateway()).charge(quote.total_eur)
            if paid:
                notes.append(f"Catering estimado: {quote.total_eur:.2f} EUR")

        if streaming:
            info = StreamingAdapter(ExternalStreamingService()).create_stream(nombre_evento)
            notes.append(f"Streaming: {info.url}")

        if not notes:
            return servicios_adicionales

        if servicios_adicionales.strip():
            return f"{servicios_adicionales} | {'; '.join(notes)}"

        return "; ".join(notes)
