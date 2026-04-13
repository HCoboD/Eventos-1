
#Ettrega dos ADAPTER LO PRINCIPAL

from __future__ import annotations
from dataclasses import dataclass


class ExternalCateringAPI:
    def get_price(self, people: int) -> dict:
        return {"total_eur": people * 20} #Calcula el precio (20 euros por cabeza)


class ExternalStreamingService:
    def start_stream(self, title: str) -> dict:
        return {"stream_url": f"https://streaming.example/{title.replace(' ', '-')}"} #Crea un URL limpio y cambia espacios por guiones)


class ExternalPaymentGateway:
    def pay(self, amount_eur: float) -> dict:
        return {"ok": True, "charged": amount_eur} #Cobro realizado


@dataclass
#objeto limpio para hacer un presupuesto de catering
class CateringQuote:
    total_eur: float


@dataclass
#lo mismo que el de antes pero de streaming
class StreamingInfo:
    url: str


class CateringAdapter:
    def __init__(self, api: ExternalCateringAPI) -> None:
        self.api = api #guarda el api para poder usarlo desde dentro

    def quote(self, people: int) -> CateringQuote:  #traduce el diccionario de la api a este objeto
        data = self.api.get_price(people)
        return CateringQuote(total_eur=float(data["total_eur"]))


class StreamingAdapter:
    def __init__(self, service: ExternalStreamingService) -> None:
        self.service = service   #Guarda el servicio de streaming

    def create_stream(self, title: str) -> StreamingInfo:
        data = self.service.start_stream(title)
        return StreamingInfo(url=str(data["stream_url"]))


class PaymentAdapter:
    def __init__(self, gateway: ExternalPaymentGateway) -> None:
        self.gateway = gateway

    def charge(self, amount_eur: float) -> bool:
        data = self.gateway.pay(amount_eur)
        return bool(data["ok"])