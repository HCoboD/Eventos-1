

#Parte añadida de la segunda entrega
from __future__ import annotations

from .composite import SingleService, ServicePackage


def pack_premium_demo() -> ServicePackage:
    premium = ServicePackage("Pack Premium")
    premium.add(SingleService(1, "Catering"))
    premium.add(SingleService(2, "Seguridad"))
    premium.add(SingleService(3, "Iluminación"))
    return premium


def obtener_ids_del_pack_demo() -> list[int]:
    pack = pack_premium_demo()
    return pack.service_ids()