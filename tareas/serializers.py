from rest_framework import serializers

from .models import Tarea


class TareaSerializer(serializers.HyperlinkedModelSerializer):
    """Serializador hipervinculado (HATEOAS): expone 'url' en vez de solo 'id'."""

    status_display = serializers.ReadOnlyField(source='get_status_display')
    dias_desde_creacion = serializers.SerializerMethodField()

    class Meta:
        model = Tarea
        fields = [
            'url', 'id', 'title', 'description',
            'status', 'status_display', 'created', 'dias_desde_creacion',
        ]
        read_only_fields = ['id', 'created']
        extra_kwargs = {
            'url': {'view_name': 'tarea-detail'},
        }

    def get_dias_desde_creacion(self, obj):
        from django.utils import timezone
        return (timezone.now() - obj.created).days

    def validate_title(self, value):
        if len(value.strip()) < 3:
            raise serializers.ValidationError(
                'El título debe tener al menos 3 caracteres.'
            )
        return value

    def validate(self, data):
        if data.get('status') == Tarea.Status.COMPLETADO and not data.get('description'):
            raise serializers.ValidationError(
                'Una tarea completada debe tener una descripción.'
            )
        return data
