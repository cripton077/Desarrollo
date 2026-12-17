"""
URL configuration for EVAS project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from EVAS.health import healthz


from django.urls import path, include  
from django.contrib.auth import views as auth_views
from rest_framework.routers import DefaultRouter
from productos.api_views import ProductoAPIViewSet



from productos.api_views import ProductoAPIViewSet, login_api, logout_api, sesion_api

# dentro de urlpatterns:


router = DefaultRouter()
router.register(r"productos", ProductoAPIViewSet, basename="api-productos")

urlpatterns = [
    path("api/sesion/", sesion_api, name="api-sesion"),
    path("api/login/", login_api, name="api-login"),
    path("api/logout/", logout_api, name="api-logout"),
    path("api/sesion/login/", login_api, name="api-sesion-login"),
    path("api/", include(router.urls)),
    path("api/sesion/logout/", logout_api, name="api-sesion-logout"),

    path("login/", auth_views.LoginView.as_view(template_name="productos/Login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path("healthz/", healthz, name="healthz"),
    path("", include("productos.urls")),
]