from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Evento
from .serializers import EventoSerializer, EventoCloneSerializer
from .prototype import EventoPrototype, EventoCloneOptions

#Para la segunda entrega
from .builder import EventoBuilder
from .services import EventoService
from .packs import build_pack_basico, build_pack_premium
from .serializers_create_with_pack import EventoCreateWithPackSerializer


class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in ("GET", "HEAD", "OPTIONS"):
            return True
        return obj.organizador_id == request.user.id


class EventoViewSet(viewsets.ModelViewSet):
    queryset = (
        Evento.objects.all()
        .select_related("tipo", "ubicacion", "organizador")
        .prefetch_related("servicios")
    )#Trae tod0 del tiron
    serializer_class = EventoSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]#reglas de seguridad

    #Buscar por filtros
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["tipo", "ubicacion", "fecha"]

    def get_queryset(self):
        #cada usuario ve solo lo suyo
        return super().get_queryset().filter(organizador=self.request.user)

    @action(detail=True, methods=["post"])
    def clone(self, request, pk=None):#Clona lo que quieras
        evento = self.get_object()
        ser = EventoCloneSerializer(data=request.data)
        ser.is_valid(raise_exception=True)

        data = ser.validated_data
        overrides = EventoCloneOptions(
            nombre=data.get("nombre"),
            fecha=data.get("fecha"),
            asistentes_max=data.get("asistentes_max"),
            ubicacion_id=data.get("ubicacion"),
            tipo_id=data.get("tipo"),
        )

        clone = EventoPrototype(evento).clonar(
            organizador_id=request.user.id,
            overrides=overrides,
        )
        return Response(
            EventoSerializer(clone, context={"request": request}).data,
            status=status.HTTP_201_CREATED,
        )

    
    #Parte añadida de la segunda entrega
    @action(detail=False, methods=["post"])
    def create_with_pack(self, request):
        ser = EventoCreateWithPackSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        data = ser.validated_data

        # 1) Elegir pack (Composite)
        if data["pack"] == "basico":
            pack = build_pack_basico()
        else:
            pack = build_pack_premium()

        servicio_ids = pack.service_ids()

        # 2) Construir draft (Builder)
        draft = (
            EventoBuilder()
            .reset(
                nombre=data["nombre"],
                fecha=data["fecha"],
                asistentes_max=data["asistentes_max"],
            )
            .set_tipo(data["tipo"])
            .set_ubicacion(data["ubicacion"])
            .add_servicios(servicio_ids)
            .build()
        )

        # 3) Crear en BD (Service + Chain validations si ya lo tienes (esto ha sido lo mas dificil de esto nuevo implementado))
        evento = EventoService().crear_desde_draft(
            organizador_id=request.user.id,
            draft=draft,
        )

        return Response(
            EventoSerializer(evento, context={"request": request}).data,
            status=status.HTTP_201_CREATED,
        )