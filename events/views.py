
#Esto lo he implementado para la segunda entrega

from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render
from .bridge import EventView, CsvEventRenderer
from .models import Evento


@login_required
def event_list(request):
    eventos = (
        Evento.objects.filter(organizador=request.user)
        .select_related("tipo", "ubicacion")
        .order_by("-fecha")
    )

    #aqui no uso renderer porque Django templates ya es como se ve la web por asi decirlo
    return render(request, "events/event_list.html", {"object_list": eventos})


@login_required
def export_eventos_csv(request):   #Para obtener datos creo que aqui los saca de la BD o deberia
    eventos = (
        Evento.objects.filter(organizador=request.user)
        .select_related("tipo", "ubicacion")
        .order_by("-fecha")
    )

    #utilizo bridge misma abstracción (EventView), distinta implementación (CsvEventRenderer)
    presenter = EventView(renderer=CsvEventRenderer()) #Especificamente para Csv
    csv_content = presenter.present_event_list(list(eventos)) #Para obtener el texto en el formato que he puesto

    response = HttpResponse(csv_content, content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="eventos.csv"'   #Para forzaar que lo descarge como Csv
    return response