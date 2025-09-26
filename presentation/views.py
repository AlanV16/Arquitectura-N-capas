"""
Vistas - Capa de Presentación
Maneja las peticiones HTTP y la presentación de datos
"""

from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib import messages
from django.core.paginator import Paginator
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from business_logic.services import UsuarioService, ProductoService
from domain.entities import Usuario, Producto
import json


class UsuarioController:
    """
    Controlador de Usuarios
    Maneja las operaciones relacionadas con usuarios
    """
    
    def __init__(self):
        self.usuario_service = UsuarioService()
    
    def listar_usuarios(self, request):
        """Listar todos los usuarios activos"""
        try:
            usuarios = self.usuario_service.obtener_usuarios_activos()
            
            # Paginación
            paginator = Paginator(usuarios, 10)
            page_number = request.GET.get('page')
            page_obj = paginator.get_page(page_number)
            
            context = {
                'usuarios': page_obj,
                'title': 'Lista de Usuarios'
            }
            return render(request, 'usuarios/lista.html', context)
        except Exception as e:
            messages.error(request, f"Error al obtener usuarios: {str(e)}")
            return render(request, 'usuarios/lista.html', {'usuarios': []})
    
    def crear_usuario(self, request):
        """Crear un nuevo usuario"""
        if request.method == 'POST':
            try:
                nombre = request.POST.get('nombre')
                email = request.POST.get('email')
                telefono = request.POST.get('telefono', '')
                tipo_usuario = request.POST.get('tipo_usuario', 'usuario')
                
                usuario = self.usuario_service.crear_usuario(
                    nombre=nombre,
                    email=email,
                    telefono=telefono,
                    tipo_usuario=tipo_usuario
                )
                
                messages.success(request, f"Usuario '{usuario.nombre}' creado exitosamente")
                return redirect('lista_usuarios')
                
            except ValueError as e:
                messages.error(request, str(e))
            except Exception as e:
                messages.error(request, f"Error al crear usuario: {str(e)}")
        
        context = {
            'title': 'Crear Usuario',
            'tipos_usuario': Usuario.TIPOS_USUARIO
        }
        return render(request, 'usuarios/crear.html', context)
    
    def editar_usuario(self, request, usuario_id):
        """Editar un usuario existente"""
        usuario = self.usuario_service.obtener_usuario(usuario_id)
        if not usuario:
            messages.error(request, "Usuario no encontrado")
            return redirect('lista_usuarios')
        
        if request.method == 'POST':
            try:
                datos_actualizacion = {}
                
                if request.POST.get('nombre'):
                    datos_actualizacion['nombre'] = request.POST.get('nombre')
                if request.POST.get('email'):
                    datos_actualizacion['email'] = request.POST.get('email')
                if request.POST.get('telefono'):
                    datos_actualizacion['telefono'] = request.POST.get('telefono')
                if request.POST.get('tipo_usuario'):
                    datos_actualizacion['tipo_usuario'] = request.POST.get('tipo_usuario')
                
                usuario_actualizado = self.usuario_service.actualizar_usuario(
                    usuario_id, **datos_actualizacion
                )
                
                if usuario_actualizado:
                    messages.success(request, "Usuario actualizado exitosamente")
                    return redirect('lista_usuarios')
                else:
                    messages.error(request, "Error al actualizar usuario")
                    
            except ValueError as e:
                messages.error(request, str(e))
            except Exception as e:
                messages.error(request, f"Error al actualizar usuario: {str(e)}")
        
        context = {
            'usuario': usuario,
            'title': f'Editar Usuario - {usuario.nombre}',
            'tipos_usuario': Usuario.TIPOS_USUARIO
        }
        return render(request, 'usuarios/editar.html', context)
    
    def eliminar_usuario(self, request, usuario_id):
        """Eliminar un usuario"""
        try:
            if self.usuario_service.desactivar_usuario(usuario_id):
                messages.success(request, "Usuario eliminado exitosamente")
            else:
                messages.error(request, "Usuario no encontrado")
        except Exception as e:
            messages.error(request, f"Error al eliminar usuario: {str(e)}")
        
        return redirect('lista_usuarios')
    
    def buscar_usuarios(self, request):
        """Buscar usuarios"""
        termino = request.GET.get('q', '')
        usuarios = []
        
        if termino:
            try:
                usuarios = self.usuario_service.buscar_usuarios(termino)
            except Exception as e:
                messages.error(request, f"Error al buscar usuarios: {str(e)}")
        
        context = {
            'usuarios': usuarios,
            'termino_busqueda': termino,
            'title': f'Resultados de búsqueda: {termino}'
        }
        return render(request, 'usuarios/buscar.html', context)


class ProductoController:
    """
    Controlador de Productos
    Maneja las operaciones relacionadas con productos
    """
    
    def __init__(self):
        self.producto_service = ProductoService()
    
    def listar_productos(self, request):
        """Listar todos los productos activos"""
        try:
            productos = self.producto_service.obtener_productos_activos()
            
            # Paginación
            paginator = Paginator(productos, 10)
            page_number = request.GET.get('page')
            page_obj = paginator.get_page(page_number)
            
            context = {
                'productos': page_obj,
                'title': 'Lista de Productos'
            }
            return render(request, 'productos/lista.html', context)
        except Exception as e:
            messages.error(request, f"Error al obtener productos: {str(e)}")
            return render(request, 'productos/lista.html', {'productos': []})
    
    def crear_producto(self, request):
        """Crear un nuevo producto"""
        if request.method == 'POST':
            try:
                nombre = request.POST.get('nombre')
                descripcion = request.POST.get('descripcion', '')
                precio = float(request.POST.get('precio'))
                categoria = request.POST.get('categoria')
                stock = int(request.POST.get('stock', 0))
                
                producto = self.producto_service.crear_producto(
                    nombre=nombre,
                    descripcion=descripcion,
                    precio=precio,
                    categoria=categoria,
                    stock=stock
                )
                
                messages.success(request, f"Producto '{producto.nombre}' creado exitosamente")
                return redirect('lista_productos')
                
            except ValueError as e:
                messages.error(request, str(e))
            except Exception as e:
                messages.error(request, f"Error al crear producto: {str(e)}")
        
        context = {
            'title': 'Crear Producto',
            'categorias': Producto.CATEGORIAS
        }
        return render(request, 'productos/crear.html', context)
    
    def editar_producto(self, request, producto_id):
        """Editar un producto existente"""
        producto = self.producto_service.obtener_producto(producto_id)
        if not producto:
            messages.error(request, "Producto no encontrado")
            return redirect('lista_productos')
        
        if request.method == 'POST':
            try:
                datos_actualizacion = {}
                
                if request.POST.get('nombre'):
                    datos_actualizacion['nombre'] = request.POST.get('nombre')
                if request.POST.get('descripcion'):
                    datos_actualizacion['descripcion'] = request.POST.get('descripcion')
                if request.POST.get('precio'):
                    datos_actualizacion['precio'] = float(request.POST.get('precio'))
                if request.POST.get('categoria'):
                    datos_actualizacion['categoria'] = request.POST.get('categoria')
                if request.POST.get('stock'):
                    datos_actualizacion['stock'] = int(request.POST.get('stock'))
                
                producto_actualizado = self.producto_service.actualizar_producto(
                    producto_id, **datos_actualizacion
                )
                
                if producto_actualizado:
                    messages.success(request, "Producto actualizado exitosamente")
                    return redirect('lista_productos')
                else:
                    messages.error(request, "Error al actualizar producto")
                    
            except ValueError as e:
                messages.error(request, str(e))
            except Exception as e:
                messages.error(request, f"Error al actualizar producto: {str(e)}")
        
        context = {
            'producto': producto,
            'title': f'Editar Producto - {producto.nombre}',
            'categorias': Producto.CATEGORIAS
        }
        return render(request, 'productos/editar.html', context)
    
    def eliminar_producto(self, request, producto_id):
        """Eliminar un producto"""
        try:
            if self.producto_service.desactivar_producto(producto_id):
                messages.success(request, "Producto eliminado exitosamente")
            else:
                messages.error(request, "Producto no encontrado")
        except Exception as e:
            messages.error(request, f"Error al eliminar producto: {str(e)}")
        
        return redirect('lista_productos')
    
    def buscar_productos(self, request):
        """Buscar productos"""
        termino = request.GET.get('q', '')
        productos = []
        
        if termino:
            try:
                productos = self.producto_service.buscar_productos(termino)
            except Exception as e:
                messages.error(request, f"Error al buscar productos: {str(e)}")
        
        context = {
            'productos': productos,
            'termino_busqueda': termino,
            'title': f'Resultados de búsqueda: {termino}'
        }
        return render(request, 'productos/buscar.html', context)
    
    def productos_por_categoria(self, request, categoria):
        """Obtener productos por categoría"""
        try:
            productos = self.producto_service.obtener_productos_por_categoria(categoria)
            
            context = {
                'productos': productos,
                'categoria': categoria,
                'title': f'Productos de la categoría: {categoria}'
            }
            return render(request, 'productos/categoria.html', context)
        except ValueError as e:
            messages.error(request, str(e))
            return redirect('lista_productos')
        except Exception as e:
            messages.error(request, f"Error al obtener productos: {str(e)}")
            return redirect('lista_productos')


# Instancias de los controladores
usuario_controller = UsuarioController()
producto_controller = ProductoController()


# Vistas principales
def home(request):
    """Página principal"""
    context = {
        'title': 'Sistema de Arquitectura en Capas',
        'description': 'Sistema que demuestra la arquitectura N-capas con Django'
    }
    return render(request, 'home.html', context)


def lista_usuarios(request):
    """Listar usuarios"""
    return usuario_controller.listar_usuarios(request)


def crear_usuario(request):
    """Crear usuario"""
    return usuario_controller.crear_usuario(request)


def editar_usuario(request, usuario_id):
    """Editar usuario"""
    return usuario_controller.editar_usuario(request, usuario_id)


def eliminar_usuario(request, usuario_id):
    """Eliminar usuario"""
    return usuario_controller.eliminar_usuario(request, usuario_id)


def buscar_usuarios(request):
    """Buscar usuarios"""
    return usuario_controller.buscar_usuarios(request)


def lista_productos(request):
    """Listar productos"""
    return producto_controller.listar_productos(request)


def crear_producto(request):
    """Crear producto"""
    return producto_controller.crear_producto(request)


def editar_producto(request, producto_id):
    """Editar producto"""
    return producto_controller.editar_producto(request, producto_id)


def eliminar_producto(request, producto_id):
    """Eliminar producto"""
    return producto_controller.eliminar_producto(request, producto_id)


def buscar_productos(request):
    """Buscar productos"""
    return producto_controller.buscar_productos(request)


def productos_por_categoria(request, categoria):
    """Productos por categoría"""
    return producto_controller.productos_por_categoria(request, categoria)


# API REST
@api_view(['GET', 'POST'])
def api_usuarios(request):
    """API REST para usuarios"""
    if request.method == 'GET':
        try:
            usuarios = usuario_controller.usuario_service.obtener_usuarios_activos()
            data = []
            for usuario in usuarios:
                data.append({
                    'id': usuario.id,
                    'nombre': usuario.nombre,
                    'email': usuario.email,
                    'telefono': usuario.telefono,
                    'tipo_usuario': usuario.tipo_usuario,
                    'activo': usuario.activo,
                    'fecha_creacion': usuario.fecha_creacion.isoformat()
                })
            return Response(data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    elif request.method == 'POST':
        try:
            data = request.data
            usuario = usuario_controller.usuario_service.crear_usuario(
                nombre=data.get('nombre'),
                email=data.get('email'),
                telefono=data.get('telefono', ''),
                tipo_usuario=data.get('tipo_usuario', 'usuario')
            )
            return Response({
                'id': usuario.id,
                'nombre': usuario.nombre,
                'email': usuario.email,
                'telefono': usuario.telefono,
                'tipo_usuario': usuario.tipo_usuario,
                'activo': usuario.activo,
                'fecha_creacion': usuario.fecha_creacion.isoformat()
            }, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET', 'POST'])
def api_productos(request):
    """API REST para productos"""
    if request.method == 'GET':
        try:
            productos = producto_controller.producto_service.obtener_productos_activos()
            data = []
            for producto in productos:
                data.append({
                    'id': producto.id,
                    'nombre': producto.nombre,
                    'descripcion': producto.descripcion,
                    'precio': float(producto.precio),
                    'categoria': producto.categoria,
                    'stock': producto.stock,
                    'activo': producto.activo,
                    'fecha_creacion': producto.fecha_creacion.isoformat()
                })
            return Response(data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    elif request.method == 'POST':
        try:
            data = request.data
            producto = producto_controller.producto_service.crear_producto(
                nombre=data.get('nombre'),
                descripcion=data.get('descripcion', ''),
                precio=float(data.get('precio')),
                categoria=data.get('categoria'),
                stock=int(data.get('stock', 0))
            )
            return Response({
                'id': producto.id,
                'nombre': producto.nombre,
                'descripcion': producto.descripcion,
                'precio': float(producto.precio),
                'categoria': producto.categoria,
                'stock': producto.stock,
                'activo': producto.activo,
                'fecha_creacion': producto.fecha_creacion.isoformat()
            }, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
