from django.contrib.auth import authenticate, login, logout
from django.middleware.csrf import get_token
from django.views.decorators.csrf import ensure_csrf_cookie
from rest_framework import status, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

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


@api_view(["GET"])
@permission_classes([AllowAny])
@ensure_csrf_cookie
def sesion_api(request):
    token = get_token(request)
    usuario = request.user.username if request.user.is_authenticated else None
    return Response({"usuario": usuario, "csrfToken": token})


@api_view(["POST"])
@permission_classes([AllowAny])
@ensure_csrf_cookie
def login_api(request):
    username = (request.data.get("username") or "").strip()
    password = request.data.get("password") or ""
    user = authenticate(request, username=username, password=password)
    if user is None:
        return Response(
            {"detail": "Credenciales inválidas."},
            status=status.HTTP_401_UNAUTHORIZED,
        )
    login(request, user)
    token = get_token(request)
    return Response({"usuario": user.username, "csrfToken": token})

@api_view(["POST"])
@permission_classes([IsAuthenticated])
def logout_api(request):
    logout(request)
    return Response(status=status.HTTP_204_NO_CONTENT)