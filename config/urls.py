from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from core.views import home

#Aquui he hecho algun retoque para la segunda entrega pero no ha cambiado practicamente nada, solo he ajustado un poco con lo nuevo

urlpatterns = [
    # Home (web)
    path("", home, name="home"),

    # Web (HTML)
    path("", include("events.web_urls")),

    # Admin
    path("admin/", admin.site.urls),

    # API + docs
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/", include("events.urls")),
]