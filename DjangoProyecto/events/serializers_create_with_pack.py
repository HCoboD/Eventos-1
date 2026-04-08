

#Parte añadida de la segunda entrega

from __future__ import annotations
from rest_framework import serializers

class EventoCreateWithPackSerializer(serializers.Serializer): #Valida la creacion de un evento una vez se elija el tipo de pack

    #Datos basicos
    nombre = serializers.CharField(max_length=200)
    fecha = serializers.DateField()
    asistentes_max = serializers.IntegerField(min_value=1)

    tipo = serializers.IntegerField() #ID tipo de evento
    ubicacion = serializers.IntegerField()#Id lugar

    pack = serializers.ChoiceField(choices=["basico", "premium"])#Para elegir entre las dos