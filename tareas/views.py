from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Tarea
from .serializers import TareaSerializer


class TareaViewSet(viewsets.ModelViewSet):
    """
    ViewSet CRUD completo para Tarea.
    GET /tareas/            -> list
    POST /tareas/           -> create
    GET /tareas/{id}/       -> retrieve
    PUT/PATCH /tareas/{id}/ -> update / partial_update
    DELETE /tareas/{id}/    -> destroy
    GET /tareas/resumen/    -> action custom
    """

    queryset = Tarea.objects.all()
    serializer_class = TareaSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status']
    search_fields = ['title', 'description']
    ordering_fields = ['created', 'title', 'status']

    @action(detail=False, methods=['get'])
    def resumen(self, request):
        data = {
            status_choice: Tarea.objects.filter(status=status_choice).count()
            for status_choice, _ in Tarea.Status.choices
        }
        return Response(data)
