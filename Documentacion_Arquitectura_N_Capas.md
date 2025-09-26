# Sistema de Arquitectura en Capas (N-Capas): Análisis y Documentación Técnica

**Autor:** Sistema de Arquitectura en Capas  
**Fecha:** 2024  
**Institución:** Proyecto Educativo de Arquitectura de Software  

---

## Resumen Ejecutivo

Este documento presenta un análisis detallado de la implementación de un sistema web basado en la arquitectura en capas (N-capas) utilizando Django y Python. El sistema demuestra la separación de responsabilidades a través de cuatro capas principales: Dominio, Acceso a Datos, Lógica de Negocio y Presentación. La implementación incluye funcionalidades completas de gestión de usuarios y productos, con una interfaz web moderna y una API REST para integración externa.

**Palabras clave:** Arquitectura en capas, Django, Python, Separación de responsabilidades, Patrón Repository, Patrón Service

---

## 1. Introducción

### 1.1 Contexto del Proyecto

La arquitectura en capas, también conocida como arquitectura N-capas, es un patrón arquitectónico fundamental en el desarrollo de software que promueve la separación de responsabilidades y la modularidad del código. Este proyecto implementa un sistema web completo que demuestra los principios y beneficios de esta arquitectura utilizando tecnologías modernas como Django y Python.

### 1.2 Objetivos

Los objetivos principales de este proyecto incluyen:

- Demostrar la implementación práctica de la arquitectura en capas
- Separar claramente las responsabilidades entre diferentes niveles del sistema
- Implementar patrones de diseño como Repository y Service
- Crear un sistema funcional con interfaz web y API REST
- Proporcionar un ejemplo educativo de buenas prácticas en arquitectura de software

### 1.3 Alcance

El sistema desarrollado incluye:

- Gestión completa de usuarios (CRUD)
- Gestión completa de productos (CRUD)
- Interfaz web moderna con Bootstrap
- API REST para integración externa
- Validaciones de negocio implementadas
- Sistema de búsqueda y filtrado
- Paginación para grandes volúmenes de datos

---

## 2. Explicación de la Página Web

### 2.1 Interfaz Principal

La página web del sistema presenta una interfaz moderna y responsiva desarrollada con Bootstrap 5. La estructura principal incluye:

#### 2.1.1 Navegación
- **Barra de navegación superior** con menú desplegable para usuarios y productos
- **Enlaces directos** a las funcionalidades principales
- **Acceso a APIs** para desarrolladores
- **Diseño responsivo** que se adapta a diferentes dispositivos

#### 2.1.2 Página de Inicio
La página principal (`home.html`) incluye:

- **Jumbotron informativo** que explica el propósito del sistema
- **Tarjetas de funcionalidades** que describen las capacidades de gestión de usuarios y productos
- **Diagrama visual de la arquitectura** mostrando las cuatro capas del sistema
- **Enlaces a la API REST** con ejemplos de uso
- **Información técnica** sobre las características implementadas

### 2.2 Gestión de Usuarios

#### 2.2.1 Lista de Usuarios
- **Tabla paginada** con información completa de usuarios
- **Formulario de búsqueda** por nombre o email
- **Indicadores visuales** para tipo de usuario y estado
- **Acciones rápidas** para editar y eliminar usuarios

#### 2.2.2 Creación de Usuarios
- **Formulario validado** con campos obligatorios y opcionales
- **Validación en tiempo real** del formato de email
- **Selección de tipo de usuario** con opciones predefinidas
- **Mensajes de confirmación** y manejo de errores

#### 2.2.3 Edición de Usuarios
- **Formulario pre-poblado** con datos existentes
- **Validación de unicidad** de email
- **Información del historial** del usuario
- **Actualización en tiempo real** de los cambios

### 2.3 Gestión de Productos

#### 2.3.1 Lista de Productos
- **Vista de tabla** con información detallada de productos
- **Filtros por categoría** con botones de navegación rápida
- **Indicadores de stock** y disponibilidad
- **Búsqueda avanzada** por nombre o descripción

#### 2.3.2 Creación de Productos
- **Formulario completo** con todos los campos necesarios
- **Validación de precios** y stock
- **Selección de categorías** predefinidas
- **Validación de datos** en tiempo real

#### 2.3.3 Edición de Productos
- **Formulario de edición** con datos existentes
- **Control de stock** y precios
- **Información de disponibilidad** del producto
- **Historial de modificaciones**

### 2.4 API REST

#### 2.4.1 Endpoint de Usuarios
- **GET /api/usuarios/**: Obtener lista de usuarios
- **POST /api/usuarios/**: Crear nuevo usuario
- **Formato JSON** para entrada y salida de datos
- **Manejo de errores** con códigos HTTP apropiados

#### 2.4.2 Endpoint de Productos
- **GET /api/productos/**: Obtener lista de productos
- **POST /api/productos/**: Crear nuevo producto
- **Estructura consistente** de respuestas
- **Validación de datos** en el servidor

---

## 3. Explicación de la Estructura N-Capas del Proyecto

### 3.1 Principios de la Arquitectura en Capas

La arquitectura en capas se basa en los siguientes principios fundamentales:

#### 3.1.1 Separación de Responsabilidades
Cada capa tiene una responsabilidad específica y bien definida, evitando la mezcla de lógica de diferentes niveles del sistema.

#### 3.1.2 Inversión de Dependencias
Las capas superiores dependen de abstracciones (interfaces) en lugar de implementaciones concretas, facilitando el mantenimiento y las pruebas.

#### 3.1.3 Principio de Responsabilidad Única
Cada clase y módulo tiene una sola razón para cambiar, promoviendo código más mantenible y comprensible.

### 3.2 Estructura de Capas Implementada

El sistema implementa cuatro capas principales:

```
┌─────────────────────────────────────┐
│        Capa de Presentación        │
│     (Views, Templates, URLs)       │
└─────────────────┬───────────────────┘
                  │
┌─────────────────▼───────────────────┐
│      Capa de Lógica de Negocio     │
│        (Services, Validaciones)     │
└─────────────────┬───────────────────┘
                  │
┌─────────────────▼───────────────────┐
│      Capa de Acceso a Datos        │
│     (Repositories, ORM, DB)        │
└─────────────────┬───────────────────┘
                  │
┌─────────────────▼───────────────────┐
│        Capa de Dominio             │
│    (Entities, Interfaces, Rules)   │
└─────────────────────────────────────┘
```

### 3.3 Flujo de Datos entre Capas

1. **Petición HTTP** → Capa de Presentación
2. **Validación de entrada** → Capa de Lógica de Negocio
3. **Aplicación de reglas** → Capa de Lógica de Negocio
4. **Acceso a datos** → Capa de Acceso a Datos
5. **Persistencia** → Base de Datos
6. **Respuesta** → Capa de Presentación

---

## 4. Explicación Detallada de Cada Componente

### 4.1 Capa de Dominio (`domain/`)

#### 4.1.1 Propósito
La capa de dominio contiene la lógica central del negocio y define las entidades principales del sistema. Es la capa más estable y no depende de ninguna otra capa.

#### 4.1.2 Componentes Principales

**4.1.2.1 Entidades (`entities.py`)**

```python
class Usuario(models.Model):
    """
    Entidad Usuario - Representa un usuario del sistema
    Contiene las reglas de negocio básicas para un usuario
    """
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    email = models.EmailField(unique=True, verbose_name="Email")
    telefono = models.CharField(max_length=20, blank=True, verbose_name="Teléfono")
    tipo_usuario = models.CharField(max_length=20, choices=TIPOS_USUARIO, default='usuario')
    activo = models.BooleanField(default=True, verbose_name="Activo")
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
```

**Características de la Entidad Usuario:**
- **Validaciones de negocio** implementadas en el método `clean()`
- **Métodos de negocio** como `activar()`, `desactivar()`, `cambiar_tipo_usuario()`
- **Validación de email** con expresiones regulares
- **Validación de teléfono** con formato internacional
- **Campos de auditoría** para seguimiento de cambios

**4.1.2.2 Entidad Producto**

```python
class Producto(models.Model):
    """
    Entidad Producto - Representa un producto del sistema
    """
    nombre = models.CharField(max_length=200, verbose_name="Nombre del Producto")
    descripcion = models.TextField(blank=True, verbose_name="Descripción")
    precio = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Precio")
    categoria = models.CharField(max_length=50, choices=CATEGORIAS, verbose_name="Categoría")
    stock = models.PositiveIntegerField(default=0, verbose_name="Stock")
    activo = models.BooleanField(default=True, verbose_name="Activo")
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)
```

**Características de la Entidad Producto:**
- **Control de stock** con métodos `reducir_stock()` y `aumentar_stock()`
- **Validación de precios** positivos
- **Categorización** predefinida
- **Método de disponibilidad** `esta_disponible()`
- **Validaciones de negocio** para stock y precios

**4.1.2.3 Interfaces (`interfaces.py`)**

Las interfaces definen los contratos que deben implementar las otras capas:

```python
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
```

**Beneficios de las Interfaces:**
- **Desacoplamiento** entre capas
- **Facilita las pruebas** con implementaciones mock
- **Permite cambios** en implementaciones sin afectar otras capas
- **Define contratos claros** entre capas

### 4.2 Capa de Acceso a Datos (`data_access/`)

#### 4.2.1 Propósito
Esta capa se encarga de la persistencia y recuperación de datos, implementando el patrón Repository para abstraer el acceso a la base de datos.

#### 4.2.2 Componentes Principales

**4.2.2.1 Repositorio de Usuarios**

```python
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
```

**Características del Repositorio:**
- **Implementación de la interfaz** `IUsuarioRepository`
- **Manejo de excepciones** con mensajes descriptivos
- **Validaciones automáticas** antes de persistir
- **Métodos CRUD completos** (Crear, Leer, Actualizar, Eliminar)
- **Búsquedas especializadas** por diferentes criterios

**4.2.2.2 Repositorio de Productos**

```python
class ProductoRepository(IProductoRepository):
    """
    Repositorio de Productos
    Implementa la interfaz IProductoRepository para el acceso a datos de productos
    """
    def obtener_por_categoria(self, categoria: str) -> List[Producto]:
        """Obtener productos por categoría"""
        try:
            return list(Producto.objects.filter(
                categoria=categoria,
                activo=True
            ))
        except Exception as e:
            raise Exception(f"Error al obtener productos por categoría: {str(e)}")
```

**Funcionalidades Especializadas:**
- **Filtrado por categoría** de productos
- **Búsqueda por nombre** con coincidencias parciales
- **Filtrado de productos activos** automáticamente
- **Obtención de productos con stock** disponible

### 4.3 Capa de Lógica de Negocio (`business_logic/`)

#### 4.3.1 Propósito
Esta capa contiene la lógica de negocio compleja, orquesta las operaciones entre diferentes componentes y aplica las reglas de negocio del sistema.

#### 4.3.2 Componentes Principales

**4.3.2.1 Servicio de Usuarios**

```python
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
```

**Características del Servicio:**
- **Validaciones de negocio** complejas
- **Orquestación** de operaciones entre componentes
- **Aplicación de reglas** de negocio
- **Manejo de errores** con mensajes descriptivos
- **Transformación de datos** antes de persistir

**4.3.2.2 Servicio de Productos**

```python
class ProductoService(IProductoService):
    """
    Servicio de Productos
    Implementa la lógica de negocio para el manejo de productos
    """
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
```

**Funcionalidades de Negocio:**
- **Control de stock** con validaciones
- **Gestión de disponibilidad** de productos
- **Validaciones de precios** y categorías
- **Operaciones de inventario** seguras

### 4.4 Capa de Presentación (`presentation/`)

#### 4.4.1 Propósito
Esta capa maneja la interacción con el usuario, procesa las peticiones HTTP y presenta los datos de manera apropiada.

#### 4.4.2 Componentes Principales

**4.4.2.1 Controladores de Usuarios**

```python
class UsuarioController:
    """
    Controlador de Usuarios
    Maneja las operaciones relacionadas con usuarios
    """
    def __init__(self):
        self.usuario_service = UsuarioService()
    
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
```

**Características del Controlador:**
- **Manejo de peticiones HTTP** GET y POST
- **Procesamiento de formularios** con validación
- **Manejo de errores** con mensajes al usuario
- **Redirecciones** apropiadas después de operaciones
- **Separación de responsabilidades** entre controladores

**4.4.2.2 API REST**

```python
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
```

**Características de la API:**
- **Endpoints RESTful** siguiendo convenciones
- **Formato JSON** para entrada y salida
- **Códigos HTTP** apropiados para respuestas
- **Manejo de errores** consistente
- **Documentación automática** con Django REST Framework

**4.4.2.3 Templates HTML**

Los templates utilizan Bootstrap 5 para crear una interfaz moderna y responsiva:

```html
<!-- Ejemplo de template base -->
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}{{ title|default:"Sistema de Arquitectura en Capas" }}{% endblock %}</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
</head>
```

**Características de los Templates:**
- **Diseño responsivo** que se adapta a diferentes dispositivos
- **Componentes reutilizables** con herencia de templates
- **Iconos Font Awesome** para mejor experiencia visual
- **Formularios validados** con JavaScript
- **Mensajes de estado** para feedback al usuario

---

## 5. Patrones de Diseño Implementados

### 5.1 Patrón Repository

El patrón Repository se implementa en la capa de acceso a datos para abstraer la lógica de persistencia:

```python
class UsuarioRepository(IUsuarioRepository):
    def obtener_por_email(self, email: str) -> Optional[Usuario]:
        """Obtener usuario por email"""
        try:
            return Usuario.objects.get(email=email)
        except ObjectDoesNotExist:
            return None
        except Exception as e:
            raise Exception(f"Error al obtener usuario por email: {str(e)}")
```

**Beneficios:**
- **Abstracción** del acceso a datos
- **Facilita las pruebas** con implementaciones mock
- **Centraliza** la lógica de consultas
- **Permite cambios** en la implementación sin afectar otras capas

### 5.2 Patrón Service

El patrón Service se implementa en la capa de lógica de negocio para encapsular operaciones complejas:

```python
class UsuarioService(IUsuarioService):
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
```

**Beneficios:**
- **Encapsula** la lógica de negocio compleja
- **Reutilizable** en diferentes contextos
- **Fácil de probar** de forma aislada
- **Mantiene** la separación de responsabilidades

### 5.3 Patrón MVC (Model-View-Controller)

El patrón MVC se implementa en la capa de presentación:

- **Model**: Entidades del dominio
- **View**: Templates HTML
- **Controller**: Views de Django

---

## 6. Validaciones y Manejo de Errores

### 6.1 Validaciones de Dominio

Las validaciones de dominio se implementan en las entidades:

```python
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
```

### 6.2 Validaciones de Negocio

Las validaciones de negocio se implementan en los servicios:

```python
def crear_usuario(self, nombre: str, email: str, telefono: str = None, 
                 tipo_usuario: str = 'usuario') -> Usuario:
    # Validar que el email no exista
    if self.usuario_repository.obtener_por_email(email):
        raise ValueError(f"Ya existe un usuario con el email: {email}")
    
    # Validar tipo de usuario
    tipos_validos = [choice[0] for choice in Usuario.TIPOS_USUARIO]
    if tipo_usuario not in tipos_validos:
        raise ValueError(f"Tipo de usuario '{tipo_usuario}' no válido")
```

### 6.3 Manejo de Errores

El sistema implementa un manejo de errores consistente en todas las capas:

```python
try:
    usuario = self.usuario_repository.crear(usuario)
    return usuario
except Exception as e:
    raise Exception(f"Error al crear usuario: {str(e)}")
```

---

## 7. Tecnologías Utilizadas

### 7.1 Backend

- **Python 3.8+**: Lenguaje de programación principal
- **Django 4.2**: Framework web para Python
- **Django REST Framework**: Para la implementación de APIs REST
- **SQLite**: Base de datos para desarrollo

### 7.2 Frontend

- **HTML5**: Estructura de las páginas
- **CSS3**: Estilos y diseño responsivo
- **Bootstrap 5**: Framework CSS para componentes
- **JavaScript**: Validaciones del lado del cliente
- **Font Awesome**: Iconos para la interfaz

### 7.3 Herramientas de Desarrollo

- **Git**: Control de versiones
- **Pip**: Gestión de dependencias
- **Virtual Environment**: Aislamiento de dependencias

---

## 8. Conclusiones

### 8.1 Logros del Proyecto

El sistema de arquitectura en capas implementado demuestra exitosamente:

1. **Separación clara de responsabilidades** entre las diferentes capas
2. **Implementación correcta** de patrones de diseño como Repository y Service
3. **Validaciones robustas** en múltiples niveles del sistema
4. **Interfaz de usuario moderna** y funcional
5. **API REST completa** para integración externa
6. **Código mantenible** y bien estructurado

### 8.2 Beneficios de la Arquitectura Implementada

- **Mantenibilidad**: Cada capa puede ser modificada independientemente
- **Testabilidad**: Las capas pueden ser probadas de forma aislada
- **Escalabilidad**: El sistema puede crecer sin afectar la estructura existente
- **Reutilización**: Los componentes pueden ser reutilizados en diferentes contextos
- **Flexibilidad**: Fácil adaptación a nuevos requerimientos

### 8.3 Aplicaciones Prácticas

Esta implementación puede servir como:

- **Ejemplo educativo** para estudiantes de arquitectura de software
- **Base de referencia** para proyectos similares
- **Demostración práctica** de buenas prácticas en desarrollo
- **Template inicial** para sistemas empresariales

### 8.4 Recomendaciones para el Futuro

Para mejorar el sistema se recomienda:

1. **Implementar pruebas unitarias** para cada capa
2. **Agregar logging** para mejor monitoreo
3. **Implementar autenticación** y autorización
4. **Agregar documentación de API** con Swagger
5. **Implementar caché** para mejorar el rendimiento
6. **Agregar métricas** y monitoreo de la aplicación

---

## Referencias

Django Software Foundation. (2024). *Django Documentation*. https://docs.djangoproject.com/

Fowler, M. (2002). *Patterns of Enterprise Application Architecture*. Addison-Wesley Professional.

Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). *Design Patterns: Elements of Reusable Object-Oriented Software*. Addison-Wesley Professional.

Martin, R. C. (2017). *Clean Architecture: A Craftsman's Guide to Software Structure and Design*. Prentice Hall.

Python Software Foundation. (2024). *Python Documentation*. https://docs.python.org/

---

**Nota**: Este documento fue generado automáticamente como parte del sistema de arquitectura en capas implementado. Para más información técnica, consulte el código fuente del proyecto y la documentación incluida en el repositorio.
