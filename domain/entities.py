"""
Entidades del Dominio - Capa de Dominio
Representa las entidades de negocio del sistema
"""

from django.db import models
from django.core.exceptions import ValidationError
import re


class Usuario(models.Model):
    """
    Entidad Usuario - Representa un usuario del sistema
    Contiene las reglas de negocio básicas para un usuario
    """
    
    TIPOS_USUARIO = [
        ('admin', 'Administrador'),
        ('usuario', 'Usuario Regular'),
        ('moderador', 'Moderador'),
    ]
    
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    email = models.EmailField(unique=True, verbose_name="Email")
    telefono = models.CharField(max_length=20, blank=True, verbose_name="Teléfono")
    tipo_usuario = models.CharField(
        max_length=20, 
        choices=TIPOS_USUARIO, 
        default='usuario',
        verbose_name="Tipo de Usuario"
    )
    activo = models.BooleanField(default=True, verbose_name="Activo")
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    fecha_actualizacion = models.DateTimeField(auto_now=True, verbose_name="Fecha de Actualización")
    
    class Meta:
        db_table = 'usuarios'
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
        ordering = ['-fecha_creacion']
    
    def __str__(self):
        return f"{self.nombre} ({self.email})"
    
    def clean(self):
        """
        Validaciones de negocio para la entidad Usuario
        """
        super().clean()
        
        # Validar formato de email
        if self.email:
            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(email_pattern, self.email):
                raise ValidationError({'email': 'El formato del email no es válido'})
        
        # Validar formato de teléfono si se proporciona
        if self.telefono:
            phone_pattern = r'^[\+]?[1-9][\d]{0,15}$'
            if not re.match(phone_pattern, self.telefono):
                raise ValidationError({'telefono': 'El formato del teléfono no es válido'})
        
        # Validar longitud del nombre
        if len(self.nombre.strip()) < 2:
            raise ValidationError({'nombre': 'El nombre debe tener al menos 2 caracteres'})
    
    def activar(self):
        """Método de negocio para activar un usuario"""
        self.activo = True
        self.save()
    
    def desactivar(self):
        """Método de negocio para desactivar un usuario"""
        self.activo = False
        self.save()
    
    def cambiar_tipo_usuario(self, nuevo_tipo):
        """Método de negocio para cambiar el tipo de usuario"""
        if nuevo_tipo in [choice[0] for choice in self.TIPOS_USUARIO]:
            self.tipo_usuario = nuevo_tipo
            self.save()
        else:
            raise ValueError(f"Tipo de usuario '{nuevo_tipo}' no válido")


class Producto(models.Model):
    """
    Entidad Producto - Representa un producto del sistema
    """
    
    CATEGORIAS = [
        ('electronica', 'Electrónica'),
        ('ropa', 'Ropa'),
        ('hogar', 'Hogar'),
        ('deportes', 'Deportes'),
        ('libros', 'Libros'),
    ]
    
    nombre = models.CharField(max_length=200, verbose_name="Nombre del Producto")
    descripcion = models.TextField(blank=True, verbose_name="Descripción")
    precio = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio")
    categoria = models.CharField(max_length=50, choices=CATEGORIAS, verbose_name="Categoría")
    stock = models.PositiveIntegerField(default=0, verbose_name="Stock")
    activo = models.BooleanField(default=True, verbose_name="Activo")
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Creación")
    fecha_actualizacion = models.DateTimeField(auto_now=True, verbose_name="Fecha de Actualización")
    
    class Meta:
        db_table = 'productos'
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'
        ordering = ['-fecha_creacion']
    
    def __str__(self):
        return f"{self.nombre} - ${self.precio}"
    
    def clean(self):
        """
        Validaciones de negocio para la entidad Producto
        """
        super().clean()
        
        # Validar precio positivo
        if self.precio <= 0:
            raise ValidationError({'precio': 'El precio debe ser mayor a 0'})
        
        # Validar stock no negativo
        if self.stock < 0:
            raise ValidationError({'stock': 'El stock no puede ser negativo'})
        
        # Validar nombre no vacío
        if not self.nombre.strip():
            raise ValidationError({'nombre': 'El nombre del producto es obligatorio'})
    
    def reducir_stock(self, cantidad):
        """Método de negocio para reducir stock"""
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a 0")
        
        if self.stock < cantidad:
            raise ValueError("No hay suficiente stock disponible")
        
        self.stock -= cantidad
        self.save()
    
    def aumentar_stock(self, cantidad):
        """Método de negocio para aumentar stock"""
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a 0")
        
        self.stock += cantidad
        self.save()
    
    def esta_disponible(self):
        """Método de negocio para verificar disponibilidad"""
        return self.activo and self.stock > 0
