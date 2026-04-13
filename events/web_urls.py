# Esto tambien s de la entrega 2 y lo podia haber metido en urls.py pero era un lio y asi lo veo mas claro y esmas sencilo asi se donde esta exactamente lo que e solo para la web

from django.urls import path
from . import views # Importamos las vistas del directorio actual (no sabia que se podia hacer a lo tonto estoy aprendiendo bastante jajaa)

#Para emparejar URLs con el navegador
urlpatterns = [
    # Ruta lista eventos navegador
    path(
        "events/",
        views.event_list,
        name="event-list"),


    #activar descargas Csv
    path(
        "events/export/csv/",
        views.export_eventos_csv,
        name="event-export-csv"),
]

