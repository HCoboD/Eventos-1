#Test para ver el adapter ( como hice en la practica anterior)
import pytest

from events.adapter import (
    ExternalCateringAPI,
    ExternalStreamingService,
    ExternalPaymentGateway,
    CateringAdapter,
    StreamingAdapter,
    PaymentAdapter,
)


def test_catering_adapter_quote():
    adapter = CateringAdapter(ExternalCateringAPI())
    quote = adapter.quote(5)
    assert quote.total_eur == 100.0


def test_streaming_adapter_create_stream():
    adapter = StreamingAdapter(ExternalStreamingService())
    info = adapter.create_stream("Mi Evento")
    assert info.url == "https://streaming.example/Mi-Evento"


def test_payment_adapter_charge():
    adapter = PaymentAdapter(ExternalPaymentGateway())
    ok = adapter.charge(50)
    assert ok is True
