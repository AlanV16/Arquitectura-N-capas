"""
URLs - Capa de Presentación
Define las rutas URL del sistema
"""

from django.urls import path
from . import views

urlpatterns = [
    # Página principal
    path('', views.home, name='home'),
    
    # URLs de Usuarios
    path('usuarios/', views.lista_usuarios, name='lista_usuarios'),
    path('usuarios/crear/', views.crear_usuario, name='crear_usuario'),
    path('usuarios/editar/<int:usuario_id>/', views.editar_usuario, name='editar_usuario'),
    path('usuarios/eliminar/<int:usuario_id>/', views.eliminar_usuario, name='eliminar_usuario'),
    path('usuarios/buscar/', views.buscar_usuarios, name='buscar_usuarios'),
    
    # URLs de Productos
    path('productos/', views.lista_productos, name='lista_productos'),
    path('productos/crear/', views.crear_producto, name='crear_producto'),
    path('productos/editar/<int:producto_id>/', views.editar_producto, name='editar_producto'),
    path('productos/eliminar/<int:producto_id>/', views.eliminar_producto, name='eliminar_producto'),
    path('productos/buscar/', views.buscar_productos, name='buscar_productos'),
    path('productos/categoria/<str:categoria>/', views.productos_por_categoria, name='productos_por_categoria'),
    
    # API REST
    path('api/usuarios/', views.api_usuarios, name='api_usuarios'),
    path('api/productos/', views.api_productos, name='api_productos'),
]
