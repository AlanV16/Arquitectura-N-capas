"""
Interfaces del Dominio - Capa de Dominio
Define los contratos (interfaces) que deben implementar las otras capas
"""

from abc import ABC, abstractmethod
from typing import List, Optional
from .entities import Usuario, Producto


class IUsuarioRepository(ABC):
    """
    Interfaz para el repositorio de Usuarios
    Define los métodos que debe implementar la capa de acceso a datos
    """
    
    @abstractmethod
    def crear(self, usuario: Usuario) -> Usuario:
        """Crear un nuevo usuario"""
        pass
    
    @abstractmethod
    def obtener_por_id(self, usuario_id: int) -> Optional[Usuario]:
        """Obtener usuario por ID"""
        pass
    
    @abstractmethod
    def obtener_por_email(self, email: str) -> Optional[Usuario]:
        """Obtener usuario por email"""
        pass
    
    @abstractmethod
    def obtener_todos(self) -> List[Usuario]:
        """Obtener todos los usuarios"""
        pass
    
    @abstractmethod
    def obtener_activos(self) -> List[Usuario]:
        """Obtener usuarios activos"""
        pass
    
    @abstractmethod
    def actualizar(self, usuario: Usuario) -> Usuario:
        """Actualizar un usuario existente"""
        pass
    
    @abstractmethod
    def eliminar(self, usuario_id: int) -> bool:
        """Eliminar un usuario"""
        pass
    
    @abstractmethod
    def buscar_por_nombre(self, nombre: str) -> List[Usuario]:
        """Buscar usuarios por nombre"""
        pass


class IProductoRepository(ABC):
    """
    Interfaz para el repositorio de Productos
    Define los métodos que debe implementar la capa de acceso a datos
    """
    
    @abstractmethod
    def crear(self, producto: Producto) -> Producto:
        """Crear un nuevo producto"""
        pass
    
    @abstractmethod
    def obtener_por_id(self, producto_id: int) -> Optional[Producto]:
        """Obtener producto por ID"""
        pass
    
    @abstractmethod
    def obtener_todos(self) -> List[Producto]:
        """Obtener todos los productos"""
        pass
    
    @abstractmethod
    def obtener_activos(self) -> List[Producto]:
        """Obtener productos activos"""
        pass
    
    @abstractmethod
    def obtener_por_categoria(self, categoria: str) -> List[Producto]:
        """Obtener productos por categoría"""
        pass
    
    @abstractmethod
    def actualizar(self, producto: Producto) -> Producto:
        """Actualizar un producto existente"""
        pass
    
    @abstractmethod
    def eliminar(self, producto_id: int) -> bool:
        """Eliminar un producto"""
        pass
    
    @abstractmethod
    def buscar_por_nombre(self, nombre: str) -> List[Producto]:
        """Buscar productos por nombre"""
        pass
    
    @abstractmethod
    def obtener_con_stock(self) -> List[Producto]:
        """Obtener productos con stock disponible"""
        pass


class IUsuarioService(ABC):
    """
    Interfaz para el servicio de Usuarios
    Define los métodos que debe implementar la capa de lógica de negocio
    """
    
    @abstractmethod
    def crear_usuario(self, nombre: str, email: str, telefono: str = None, tipo_usuario: str = 'usuario') -> Usuario:
        """Crear un nuevo usuario con validaciones de negocio"""
        pass
    
    @abstractmethod
    def obtener_usuario(self, usuario_id: int) -> Optional[Usuario]:
        """Obtener usuario por ID"""
        pass
    
    @abstractmethod
    def obtener_usuarios_activos(self) -> List[Usuario]:
        """Obtener todos los usuarios activos"""
        pass
    
    @abstractmethod
    def actualizar_usuario(self, usuario_id: int, **kwargs) -> Optional[Usuario]:
        """Actualizar usuario con validaciones de negocio"""
        pass
    
    @abstractmethod
    def desactivar_usuario(self, usuario_id: int) -> bool:
        """Desactivar usuario (soft delete)"""
        pass
    
    @abstractmethod
    def buscar_usuarios(self, termino_busqueda: str) -> List[Usuario]:
        """Buscar usuarios por nombre o email"""
        pass


class IProductoService(ABC):
    """
    Interfaz para el servicio de Productos
    Define los métodos que debe implementar la capa de lógica de negocio
    """
    
    @abstractmethod
    def crear_producto(self, nombre: str, descripcion: str, precio: float, 
                      categoria: str, stock: int = 0) -> Producto:
        """Crear un nuevo producto con validaciones de negocio"""
        pass
    
    @abstractmethod
    def obtener_producto(self, producto_id: int) -> Optional[Producto]:
        """Obtener producto por ID"""
        pass
    
    @abstractmethod
    def obtener_productos_activos(self) -> List[Producto]:
        """Obtener todos los productos activos"""
        pass
    
    @abstractmethod
    def actualizar_producto(self, producto_id: int, **kwargs) -> Optional[Producto]:
        """Actualizar producto con validaciones de negocio"""
        pass
    
    @abstractmethod
    def desactivar_producto(self, producto_id: int) -> bool:
        """Desactivar producto (soft delete)"""
        pass
    
    @abstractmethod
    def buscar_productos(self, termino_busqueda: str) -> List[Producto]:
        """Buscar productos por nombre o descripción"""
        pass
    
    @abstractmethod
    def obtener_productos_por_categoria(self, categoria: str) -> List[Producto]:
        """Obtener productos por categoría"""
        pass
    
    @abstractmethod
    def actualizar_stock(self, producto_id: int, nueva_cantidad: int) -> bool:
        """Actualizar stock de un producto"""
        pass
