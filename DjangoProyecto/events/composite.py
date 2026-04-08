from __future__ import annotations
from dataclasses import dataclass, field
from typing import Iterable


class ServiceComponent:
    def service_ids(self) -> list[int]: #Devuelve una lista de los IDs de Servicios
        raise NotImplementedError
    def describe(self) -> str: #Devuelve una descripcion
        raise NotImplementedError


@dataclass(frozen=True) #Hace que el objeto sea inmutable
class SingleService(ServiceComponent):
    id: int
    name: str = ""

    def service_ids(self) -> list[int]:
        return [self.id]#Como es uno solo solo devuelve una lista y el id es el sullo

    def describe(self) -> str:
        return self.name or f"Servicio({self.id})"#Devuelve el nombre


@dataclass
class ServicePackage(ServiceComponent):

    name: str
    children: list[ServiceComponent] = field(default_factory=list)#Para crear una lista nueva y evitar errores de memoria (Aqui he tenido que usar ayuda para usarlo y entenderlo)


    def add(self, component: ServiceComponent) -> None:#Añade un solo componente al grupo
        self.children.append(component)

    def extend(self, components: Iterable[ServiceComponent]) -> None: #Como el anterior peor no solo con uno sino con varios
        self.children.extend(list(components))

    def service_ids(self) -> list[int]:
        #Llama a todos los hijos (si esta en otro paquete lo vuelve a llamar (recursion)
        ids: list[int] = []
        for c in self.children:
            ids.extend(c.service_ids())



        #Para elimiinar Ids duplicados
        seen = set()
        result = [x for x in ids if not (x in seen or seen.add(x))]
        return result

    def describe(self) -> str: #que hay dentro del paquete
        parts = ", ".join([c.describe() for c in self.children]) or "vacío"
        return f"{self.name}: [{parts}]"