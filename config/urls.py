from django.contrib import admin
from django.apps import apps
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework.viewsets import ReadOnlyModelViewSet, ModelViewSet

from api.serializers import crear_serializer
from rest_framework.permissions import AllowAny


router = DefaultRouter()

for modelo in apps.get_app_config("api").get_models():
    serializer = crear_serializer(modelo)
    vista = type(
        f"{modelo.__name__}ReadOnlyViewSet",
        (ModelViewSet,),
        {
            "queryset": modelo.objects.all(),
            "serializer_class": serializer,
            "permission_classes": [AllowAny],
        },
    )
    router.register(
        modelo._meta.model_name,
        vista,
        basename=modelo._meta.label_lower.replace(".", "-"),
    )


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
]