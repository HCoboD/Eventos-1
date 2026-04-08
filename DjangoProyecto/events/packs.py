

#Parte añadida de la segunda entrega

from __future__ import annotations
from .composite import SingleService, ServicePackage
from .models import Servicio


def build_pack_basico() -> ServicePackage: #Construye y devuelve un paquete con solo catering
    pack = ServicePackage("Pack Básico")
    catering = Servicio.objects.get(nombre__iexact="catering")
    pack.add(SingleService(catering.id, catering.nombre))

    return pack


def build_pack_premium() -> ServicePackage: #Construye y devuelve un paquete 2premium" que tiene las 3 cosas que se pueden ver en el codigo
    pack = ServicePackage("Pack Premium")
    catering = Servicio.objects.get(nombre__iexact="catering")
    seguridad = Servicio.objects.get(nombre__iexact="seguridad")
    iluminacion = Servicio.objects.get(nombre__iexact="iluminacion")

    pack.add(SingleService(catering.id, catering.nombre))
    pack.add(SingleService(seguridad.id, seguridad.nombre))
    pack.add(SingleService(iluminacion.id, iluminacion.nombre))

    return pack