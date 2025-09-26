"""
Servicios de Negocio - Capa de Lógica de Negocio
Implementa la lógica de negocio y reglas del sistema
"""

from typing import List, Optional
from domain.entities import Usuario, Producto
from domain.interfaces import IUsuarioService, IProductoService, IUsuarioRepository, IProductoRepository
from data_access.repositories import UsuarioRepository, ProductoRepository


class UsuarioService(IUsuarioService):
    """
    Servicio de Usuarios
    Implementa la lógica de negocio para el manejo de usuarios
    """
    
    def __init__(self):
        self.usuario_repository = UsuarioRepository()
    
    def crear_usuario(self, nombre: str, email: str, telefono: str = None, 
                     tipo_usuario: str = 'usuario') -> Usuario:
        """
        Crear un nuevo usuario con validaciones de negocio
        """
        # Validar que el email no exista
        if self.usuario_repository.obtener_por_email(email):
            raise ValueError(f"Ya existe un usuario con el email: {email}")
        
        # Validar tipo de usuario
        tipos_validos = [choice[0] for choice in Usuario.TIPOS_USUARIO]
        if tipo_usuario not in tipos_validos:
            raise ValueError(f"Tipo de usuario '{tipo_usuario}' no válido")
        
        # Crear el usuario
        usuario = Usuario(
            nombre=nombre.strip(),
            email=email.lower().strip(),
            telefono=telefono.strip() if telefono else '',
            tipo_usuario=tipo_usuario
        )
        
        return self.usuario_repository.crear(usuario)
    
    def obtener_usuario(self, usuario_id: int) -> Optional[Usuario]:
        """Obtener usuario por ID"""
        return self.usuario_repository.obtener_por_id(usuario_id)
    
    def obtener_usuarios_activos(self) -> List[Usuario]:
        """Obtener todos los usuarios activos"""
        return self.usuario_repository.obtener_activos()
    
    def actualizar_usuario(self, usuario_id: int, **kwargs) -> Optional[Usuario]:
        """
        Actualizar usuario con validaciones de negocio
        """
        usuario = self.usuario_repository.obtener_por_id(usuario_id)
        if not usuario:
            return None
        
        # Validar email único si se está cambiando
        if 'email' in kwargs and kwargs['email'] != usuario.email:
            if self.usuario_repository.obtener_por_email(kwargs['email']):
                raise ValueError(f"Ya existe un usuario con el email: {kwargs['email']}")
            kwargs['email'] = kwargs['email'].lower().strip()
        
        # Validar tipo de usuario si se está cambiando
        if 'tipo_usuario' in kwargs:
            tipos_validos = [choice[0] for choice in Usuario.TIPOS_USUARIO]
            if kwargs['tipo_usuario'] not in tipos_validos:
                raise ValueError(f"Tipo de usuario '{kwargs['tipo_usuario']}' no válido")
        
        # Actualizar campos
        for campo, valor in kwargs.items():
            if hasattr(usuario, campo):
                setattr(usuario, campo, valor)
        
        return self.usuario_repository.actualizar(usuario)
    
    def desactivar_usuario(self, usuario_id: int) -> bool:
        """Desactivar usuario (soft delete)"""
        return self.usuario_repository.eliminar(usuario_id)
    
    def buscar_usuarios(self, termino_busqueda: str) -> List[Usuario]:
        """Buscar usuarios por nombre o email"""
        if not termino_busqueda.strip():
            return []
        
        # Buscar por nombre
        usuarios_por_nombre = self.usuario_repository.buscar_por_nombre(termino_busqueda)
        
        # Buscar por email
        usuario_por_email = self.usuario_repository.obtener_por_email(termino_busqueda)
        usuarios_por_email = [usuario_por_email] if usuario_por_email else []
        
        # Combinar resultados y eliminar duplicados
        todos_usuarios = usuarios_por_nombre + usuarios_por_email
        usuarios_unicos = []
        ids_vistos = set()
        
        for usuario in todos_usuarios:
            if usuario.id not in ids_vistos:
                usuarios_unicos.append(usuario)
                ids_vistos.add(usuario.id)
        
        return usuarios_unicos


class ProductoService(IProductoService):
    """
    Servicio de Productos
    Implementa la lógica de negocio para el manejo de productos
    """
    
    def __init__(self):
        self.producto_repository = ProductoRepository()
    
    def crear_producto(self, nombre: str, descripcion: str, precio: float, 
                      categoria: str, stock: int = 0) -> Producto:
        """
        Crear un nuevo producto con validaciones de negocio
        """
        # Validar precio positivo
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a 0")
        
        # Validar stock no negativo
        if stock < 0:
            raise ValueError("El stock no puede ser negativo")
        
        # Validar categoría válida
        categorias_validas = [choice[0] for choice in Producto.CATEGORIAS]
        if categoria not in categorias_validas:
            raise ValueError(f"Categoría '{categoria}' no válida")
        
        # Crear el producto
        producto = Producto(
            nombre=nombre.strip(),
            descripcion=descripcion.strip(),
            precio=precio,
            categoria=categoria,
            stock=stock
        )
        
        return self.producto_repository.crear(producto)
    
    def obtener_producto(self, producto_id: int) -> Optional[Producto]:
        """Obtener producto por ID"""
        return self.producto_repository.obtener_por_id(producto_id)
    
    def obtener_productos_activos(self) -> List[Producto]:
        """Obtener todos los productos activos"""
        return self.producto_repository.obtener_activos()
    
    def actualizar_producto(self, producto_id: int, **kwargs) -> Optional[Producto]:
        """
        Actualizar producto con validaciones de negocio
        """
        producto = self.producto_repository.obtener_por_id(producto_id)
        if not producto:
            return None
        
        # Validar precio si se está cambiando
        if 'precio' in kwargs and kwargs['precio'] <= 0:
            raise ValueError("El precio debe ser mayor a 0")
        
        # Validar stock si se está cambiando
        if 'stock' in kwargs and kwargs['stock'] < 0:
            raise ValueError("El stock no puede ser negativo")
        
        # Validar categoría si se está cambiando
        if 'categoria' in kwargs:
            categorias_validas = [choice[0] for choice in Producto.CATEGORIAS]
            if kwargs['categoria'] not in categorias_validas:
                raise ValueError(f"Categoría '{kwargs['categoria']}' no válida")
        
        # Actualizar campos
        for campo, valor in kwargs.items():
            if hasattr(producto, campo):
                setattr(producto, campo, valor)
        
        return self.producto_repository.actualizar(producto)
    
    def desactivar_producto(self, producto_id: int) -> bool:
        """Desactivar producto (soft delete)"""
        return self.producto_repository.eliminar(producto_id)
    
    def buscar_productos(self, termino_busqueda: str) -> List[Producto]:
        """Buscar productos por nombre o descripción"""
        if not termino_busqueda.strip():
            return []
        
        return self.producto_repository.buscar_por_nombre(termino_busqueda)
    
    def obtener_productos_por_categoria(self, categoria: str) -> List[Producto]:
        """Obtener productos por categoría"""
        # Validar categoría válida
        categorias_validas = [choice[0] for choice in Producto.CATEGORIAS]
        if categoria not in categorias_validas:
            raise ValueError(f"Categoría '{categoria}' no válida")
        
        return self.producto_repository.obtener_por_categoria(categoria)
    
    def actualizar_stock(self, producto_id: int, nueva_cantidad: int) -> bool:
        """
        Actualizar stock de un producto con validaciones de negocio
        """
        if nueva_cantidad < 0:
            raise ValueError("El stock no puede ser negativo")
        
        producto = self.producto_repository.obtener_por_id(producto_id)
        if not producto:
            return False
        
        producto.stock = nueva_cantidad
        self.producto_repository.actualizar(producto)
        return True
    
    def reducir_stock(self, producto_id: int, cantidad: int) -> bool:
        """
        Reducir stock de un producto (para ventas)
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a 0")
        
        producto = self.producto_repository.obtener_por_id(producto_id)
        if not producto:
            raise ValueError("Producto no encontrado")
        
        if not producto.esta_disponible():
            raise ValueError("El producto no está disponible")
        
        if producto.stock < cantidad:
            raise ValueError("No hay suficiente stock disponible")
        
        producto.reducir_stock(cantidad)
        return True
    
    def aumentar_stock(self, producto_id: int, cantidad: int) -> bool:
        """
        Aumentar stock de un producto (para compras)
        """
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a 0")
        
        producto = self.producto_repository.obtener_por_id(producto_id)
        if not producto:
            raise ValueError("Producto no encontrado")
        
        producto.aumentar_stock(cantidad)
        return True
