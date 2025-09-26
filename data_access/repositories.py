"""
Repositorios - Capa de Acceso a Datos
Implementa los repositorios que manejan el acceso a la base de datos
"""

from typing import List, Optional
from django.db import models
from django.core.exceptions import ObjectDoesNotExist
from domain.entities import Usuario, Producto
from domain.interfaces import IUsuarioRepository, IProductoRepository


class UsuarioRepository(IUsuarioRepository):
    """
    Repositorio de Usuarios
    Implementa la interfaz IUsuarioRepository para el acceso a datos de usuarios
    """
    
    def crear(self, usuario: Usuario) -> Usuario:
        """Crear un nuevo usuario en la base de datos"""
        try:
            usuario.full_clean()  # Ejecutar validaciones
            usuario.save()
            return usuario
        except Exception as e:
            raise Exception(f"Error al crear usuario: {str(e)}")
    
    def obtener_por_id(self, usuario_id: int) -> Optional[Usuario]:
        """Obtener usuario por ID"""
        try:
            return Usuario.objects.get(id=usuario_id)
        except ObjectDoesNotExist:
            return None
        except Exception as e:
            raise Exception(f"Error al obtener usuario por ID: {str(e)}")
    
    def obtener_por_email(self, email: str) -> Optional[Usuario]:
        """Obtener usuario por email"""
        try:
            return Usuario.objects.get(email=email)
        except ObjectDoesNotExist:
            return None
        except Exception as e:
            raise Exception(f"Error al obtener usuario por email: {str(e)}")
    
    def obtener_todos(self) -> List[Usuario]:
        """Obtener todos los usuarios"""
        try:
            return list(Usuario.objects.all())
        except Exception as e:
            raise Exception(f"Error al obtener todos los usuarios: {str(e)}")
    
    def obtener_activos(self) -> List[Usuario]:
        """Obtener usuarios activos"""
        try:
            return list(Usuario.objects.filter(activo=True))
        except Exception as e:
            raise Exception(f"Error al obtener usuarios activos: {str(e)}")
    
    def actualizar(self, usuario: Usuario) -> Usuario:
        """Actualizar un usuario existente"""
        try:
            usuario.full_clean()  # Ejecutar validaciones
            usuario.save()
            return usuario
        except Exception as e:
            raise Exception(f"Error al actualizar usuario: {str(e)}")
    
    def eliminar(self, usuario_id: int) -> bool:
        """Eliminar un usuario (soft delete)"""
        try:
            usuario = Usuario.objects.get(id=usuario_id)
            usuario.activo = False
            usuario.save()
            return True
        except ObjectDoesNotExist:
            return False
        except Exception as e:
            raise Exception(f"Error al eliminar usuario: {str(e)}")
    
    def buscar_por_nombre(self, nombre: str) -> List[Usuario]:
        """Buscar usuarios por nombre"""
        try:
            return list(Usuario.objects.filter(
                nombre__icontains=nombre,
                activo=True
            ))
        except Exception as e:
            raise Exception(f"Error al buscar usuarios por nombre: {str(e)}")


class ProductoRepository(IProductoRepository):
    """
    Repositorio de Productos
    Implementa la interfaz IProductoRepository para el acceso a datos de productos
    """
    
    def crear(self, producto: Producto) -> Producto:
        """Crear un nuevo producto en la base de datos"""
        try:
            producto.full_clean()  # Ejecutar validaciones
            producto.save()
            return producto
        except Exception as e:
            raise Exception(f"Error al crear producto: {str(e)}")
    
    def obtener_por_id(self, producto_id: int) -> Optional[Producto]:
        """Obtener producto por ID"""
        try:
            return Producto.objects.get(id=producto_id)
        except ObjectDoesNotExist:
            return None
        except Exception as e:
            raise Exception(f"Error al obtener producto por ID: {str(e)}")
    
    def obtener_todos(self) -> List[Producto]:
        """Obtener todos los productos"""
        try:
            return list(Producto.objects.all())
        except Exception as e:
            raise Exception(f"Error al obtener todos los productos: {str(e)}")
    
    def obtener_activos(self) -> List[Producto]:
        """Obtener productos activos"""
        try:
            return list(Producto.objects.filter(activo=True))
        except Exception as e:
            raise Exception(f"Error al obtener productos activos: {str(e)}")
    
    def obtener_por_categoria(self, categoria: str) -> List[Producto]:
        """Obtener productos por categoría"""
        try:
            return list(Producto.objects.filter(
                categoria=categoria,
                activo=True
            ))
        except Exception as e:
            raise Exception(f"Error al obtener productos por categoría: {str(e)}")
    
    def actualizar(self, producto: Producto) -> Producto:
        """Actualizar un producto existente"""
        try:
            producto.full_clean()  # Ejecutar validaciones
            producto.save()
            return producto
        except Exception as e:
            raise Exception(f"Error al actualizar producto: {str(e)}")
    
    def eliminar(self, producto_id: int) -> bool:
        """Eliminar un producto (soft delete)"""
        try:
            producto = Producto.objects.get(id=producto_id)
            producto.activo = False
            producto.save()
            return True
        except ObjectDoesNotExist:
            return False
        except Exception as e:
            raise Exception(f"Error al eliminar producto: {str(e)}")
    
    def buscar_por_nombre(self, nombre: str) -> List[Producto]:
        """Buscar productos por nombre"""
        try:
            return list(Producto.objects.filter(
                nombre__icontains=nombre,
                activo=True
            ))
        except Exception as e:
            raise Exception(f"Error al buscar productos por nombre: {str(e)}")
    
    def obtener_con_stock(self) -> List[Producto]:
        """Obtener productos con stock disponible"""
        try:
            return list(Producto.objects.filter(
                stock__gt=0,
                activo=True
            ))
        except Exception as e:
            raise Exception(f"Error al obtener productos con stock: {str(e)}")
