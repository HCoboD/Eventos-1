from __future__ import annotations
from dataclasses import dataclass
from datetime import date
from core.singleton import ConfiguracionGlobal
from .builder import EventoDraft


class ValidationError(Exception): #Excepcion para controlar algunos errores especificos.
    pass


@dataclass
class Validator:

    next: "Validator | None" = None #Para referenciar al siguiente

    def set_next(self, next_validator: "Validator") -> "Validator": #Define quien es el siguente en la lista a para el encadenamiento.
        self.next = next_validator
        return next_validator

    def validate(self, *, draft: EventoDraft, cfg: ConfiguracionGlobal) -> None: #Valida su parte y si esta bien pasa al siguiente.
        self._validate(draft=draft, cfg=cfg)
        if self.next:
            self.next.validate(draft=draft, cfg=cfg)

    def _validate(self, *, draft: EventoDraft, cfg: ConfiguracionGlobal) -> None: #Metodo abstracto que implementan las hjias
        raise NotImplementedError

#Aqui controlo alguna excepcion.

class FechaValidator(Validator): # Se me a ocurrido hacerlo asi para controlar que la fecha no sea antes de ese mismo dia ya que no tendria sentido
    def _validate(self, *, draft: EventoDraft, cfg: ConfiguracionGlobal) -> None:
        if draft.fecha < date.today():
            raise ValidationError("La fecha del evento no puede ser anterior a el dia de hoy.")

class CapacidadValidator(Validator):
    def _validate(self, *, draft: EventoDraft, cfg: ConfiguracionGlobal) -> None:
        if draft.asistentes_max <= 0:
            raise ValidationError("La capacidad (asistentes maximos) debe ser mayor que 0.")

        global_cfg = cfg.get()
        if draft.asistentes_max > global_cfg.max_asistentes:
            raise ValidationError(
                f"La capacidad supera el máximo permitido ({global_cfg.max_asistentes})."
            )#Ns por que el controolar que no se puedan meter mas de la cantidad máxima me ha costado más de entender como haceerlo y crearlo



class PresupuestoValidator(Validator):

    def _validate(self, *, draft: EventoDraft, cfg: ConfiguracionGlobal) -> None:   #Comprueba si el presupuesto estimado es suficiente para el número de asistentes.
        presupuesto_max = 10000
        coste_estimado = draft.asistentes_max * 10

        if coste_estimado > presupuesto_max: # Si el coste supera el limite lanzamos un error
            raise ValidationError(
                f"Presupuesto insuficiente: coste estimado {coste_estimado}€ supera {presupuesto_max}€."
            )


class DisponibilidadServiciosValidator(Validator):

    def _validate(self, *, draft: EventoDraft, cfg: ConfiguracionGlobal) -> None:   #Para que no puedan crearse mas de 5 servicios(ya que no funcionaria)
        if len(draft.servicio_ids) > 5:
            raise ValidationError("No hay disponibilidad para tantos servicios (máximo 5).")


class ServiciosValidator(Validator):
    def _validate(self, *, draft: EventoDraft, cfg: ConfiguracionGlobal) -> None:
        if draft.catering and not draft.servicio_ids:
            raise ValidationError(
                "Si activas catering, selecciona al menos un servicio relacionado."
            )


def build_event_validation_chain() -> Validator:
    head = FechaValidator()
    head.set_next(CapacidadValidator()) \
        .set_next(PresupuestoValidator()) \
        .set_next(DisponibilidadServiciosValidator()) \
        .set_next(ServiciosValidator())
    return head