from rest_framework import serializers


def crear_serializer(modelo):
    class SerializerModelo(serializers.ModelSerializer):
        class Meta:
            model = modelo
            fields = "__all__"

    SerializerModelo.__name__ = f"{modelo.__name__}Serializer"
    return SerializerModelo