#Patron de bridge (añadido en esta segunda practica)

from __future__ import annotations
import csv
import io
from dataclasses import dataclass
from typing import Any
from .models import Evento


class EventRenderer: #Define el estandar
    def render_event_list(self, eventos: list[Evento]) -> Any: #Si una clase hija no redefine esta clase dara un error
        raise NotImplementedError


class JsonEventRenderer(EventRenderer): #(Esta clase se especializa en Json)
    def render_event_list(self, eventos: list[Evento]) -> list[dict]: #impleementa el metodo obligatorio
        return [
            {
                "id": e.id,
                "nombre": e.nombre,
                "fecha": str(e.fecha),
                "tipo": str(e.tipo),
                "ubicacion": str(e.ubicacion),
            }
            # para recorrer los evetos voy a utilizar un bucle
            for e in eventos
        ]


class CsvEventRenderer(EventRenderer):     #(a diferencia del anterior este es en formato Csv)
    def render_event_list(self, eventos: list[Evento]) -> str:
        output = io.StringIO() #Bufeer temporal
        writer = csv.writer(output)
        writer.writerow(["id", "nombre", "fecha", "tipo", "ubicacion"])

        #Bucel para recorrer la lista de eventos y escribir sus datos
        for e in eventos:
            writer.writerow([e.id, e.nombre, e.fecha, str(e.tipo), str(e.ubicacion)])#Se podria poner con un enter despues de cada coma pero como cabe en una linea lo veo mas simple y se entiende igual asi que lo voy a dejara así aunque suelo hacerlo de la otra manera

        return output.getvalue()



@dataclass
class EventView:
    renderer: EventRenderer #Guardo q a elegido(Json/Csv)

    def present_event_list(self, eventos: list[Evento]) -> Any:
        return self.renderer.render_event_list(eventos)
