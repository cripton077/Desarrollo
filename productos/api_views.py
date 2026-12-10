from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Producto
from .serializers import ProductoSerializer

class ProductoAPIViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = ProductoSerializer

    # Evita BOLA: cada usuario solo consulta y opera sobre sus propios productos
    def get_queryset(self):
        return Producto.objects.filter(owner=self.request.user)

    # Asigna automáticamente al usuario logueado como dueño al crear
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)