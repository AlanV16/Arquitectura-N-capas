# Sistema de Arquitectura en Capas (N-Capas)

Este proyecto demuestra la implementación de la arquitectura en capas (N-capas) utilizando Django y Python. El sistema separa las responsabilidades en diferentes capas para mantener un código organizado, mantenible y escalable.

## 🏗️ Arquitectura del Sistema

### Capas Implementadas

1. **Capa de Dominio** (`domain/`)
   - **Entidades**: Modelos de negocio (Usuario, Producto)
   - **Interfaces**: Contratos que definen las operaciones
   - **Reglas de Negocio**: Validaciones y lógica del dominio

2. **Capa de Acceso a Datos** (`data_access/`)
   - **Repositorios**: Implementación de las interfaces del dominio
   - **ORM**: Manejo de la persistencia de datos
   - **Mapeo**: Conversión entre entidades y modelos de base de datos

3. **Capa de Lógica de Negocio** (`business_logic/`)
   - **Servicios**: Implementación de la lógica de negocio
   - **Validaciones**: Reglas de negocio complejas
   - **Orquestación**: Coordinación entre diferentes operaciones

4. **Capa de Presentación** (`presentation/`)
   - **Views**: Controladores que manejan las peticiones HTTP
   - **Templates**: Interfaces de usuario (HTML)
   - **URLs**: Enrutamiento de las peticiones
   - **API REST**: Endpoints para integración

## 🚀 Características

- ✅ **Separación de Responsabilidades**: Cada capa tiene una función específica
- ✅ **Inversión de Dependencias**: Las capas superiores dependen de abstracciones
- ✅ **Validaciones de Negocio**: Reglas implementadas en el lugar correcto
- ✅ **Manejo de Errores**: Gestión centralizada de excepciones
- ✅ **API REST**: Endpoints para integración externa
- ✅ **Interfaz Web**: UI moderna con Bootstrap
- ✅ **Paginación**: Para listas grandes de datos
- ✅ **Búsqueda**: Funcionalidad de búsqueda en usuarios y productos

## 📋 Requisitos

- Python 3.8+
- Django 4.2+
- SQLite (incluido con Python)

## 🛠️ Instalación

1. **Clonar el repositorio**
   ```bash
   git clone <url-del-repositorio>
   cd "Arquitectura en capas"
   ```

2. **Crear entorno virtual**
   ```bash
   python -m venv venv
   
   # En Windows
   venv\Scripts\activate
   
   # En Linux/Mac
   source venv/bin/activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar la base de datos**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Crear superusuario (opcional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Ejecutar el servidor**
   ```bash
   python manage.py runserver
   ```

7. **Acceder al sistema**
   - Aplicación web: http://127.0.0.1:8000/
   - Panel de administración: http://127.0.0.1:8000/admin/
   - API Usuarios: http://127.0.0.1:8000/api/usuarios/
   - API Productos: http://127.0.0.1:8000/api/productos/

## 📚 Uso del Sistema

### Gestión de Usuarios

- **Crear Usuario**: Formulario con validaciones de email único
- **Listar Usuarios**: Tabla paginada con información completa
- **Editar Usuario**: Modificación de datos con validaciones
- **Buscar Usuarios**: Búsqueda por nombre o email
- **Eliminar Usuario**: Soft delete (desactivación)

### Gestión de Productos

- **Crear Producto**: Formulario con categorías y validaciones
- **Listar Productos**: Tabla con filtros por categoría
- **Editar Producto**: Modificación de datos y stock
- **Buscar Productos**: Búsqueda por nombre o descripción
- **Filtrar por Categoría**: Navegación por categorías
- **Control de Stock**: Gestión de inventario

### API REST

#### Usuarios API
```bash
# Obtener todos los usuarios
GET /api/usuarios/

# Crear un usuario
POST /api/usuarios/
{
    "nombre": "Juan Pérez",
    "email": "juan@ejemplo.com",
    "telefono": "+1234567890",
    "tipo_usuario": "usuario"
}
```

#### Productos API
```bash
# Obtener todos los productos
GET /api/productos/

# Crear un producto
POST /api/productos/
{
    "nombre": "Laptop Gaming",
    "descripcion": "Laptop para gaming de alta gama",
    "precio": 1299.99,
    "categoria": "electronica",
    "stock": 10
}
```

## 🏛️ Principios de Arquitectura

### 1. Separación de Responsabilidades
- **Dominio**: Solo lógica de negocio y reglas
- **Acceso a Datos**: Solo persistencia y recuperación
- **Lógica de Negocio**: Solo coordinación y validaciones complejas
- **Presentación**: Solo interfaz y manejo de peticiones

### 2. Inversión de Dependencias
- Las capas superiores dependen de interfaces (abstracciones)
- Las implementaciones concretas están en capas inferiores
- Fácil testing y mantenimiento

### 3. Principio de Responsabilidad Única
- Cada clase tiene una sola razón para cambiar
- Métodos pequeños y enfocados
- Código más legible y mantenible

## 🧪 Testing

Para ejecutar las pruebas del sistema:

```bash
python manage.py test
```

## 📁 Estructura del Proyecto

```
Arquitectura en capas/
├── domain/                    # Capa de Dominio
│   ├── entities.py           # Entidades de negocio
│   ├── interfaces.py         # Contratos/interfaces
│   └── apps.py              # Configuración de la app
├── data_access/              # Capa de Acceso a Datos
│   ├── repositories.py       # Implementación de repositorios
│   └── apps.py              # Configuración de la app
├── business_logic/           # Capa de Lógica de Negocio
│   ├── services.py          # Servicios de negocio
│   └── apps.py              # Configuración de la app
├── presentation/             # Capa de Presentación
│   ├── views.py             # Controladores
│   ├── urls.py              # Enrutamiento
│   └── apps.py              # Configuración de la app
├── templates/                # Templates HTML
│   ├── base.html            # Template base
│   ├── home.html            # Página principal
│   ├── usuarios/            # Templates de usuarios
│   └── productos/           # Templates de productos
├── layered_architecture/     # Configuración del proyecto
│   ├── settings.py          # Configuración
│   ├── urls.py              # URLs principales
│   └── wsgi.py              # WSGI
├── manage.py                # Script de gestión
├── requirements.txt         # Dependencias
└── README.md               # Este archivo
```

## 🔧 Tecnologías Utilizadas

- **Backend**: Django 4.2, Python 3.8+
- **Base de Datos**: SQLite (desarrollo)
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **API**: Django REST Framework
- **ORM**: Django ORM

## 📖 Conceptos Demostrados

1. **Arquitectura en Capas**: Separación clara de responsabilidades
2. **Patrón Repository**: Abstracción del acceso a datos
3. **Patrón Service**: Encapsulación de la lógica de negocio
4. **Inversión de Dependencias**: Uso de interfaces
5. **Validaciones de Negocio**: Reglas implementadas correctamente
6. **Manejo de Errores**: Gestión centralizada de excepciones
7. **API REST**: Diseño de endpoints RESTful
8. **Interfaz de Usuario**: UI responsiva y moderna

## 🤝 Contribuciones

Este proyecto es educativo y está diseñado para demostrar conceptos de arquitectura de software. Las contribuciones son bienvenidas para mejorar la implementación o agregar nuevas funcionalidades.

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo LICENSE para más detalles.

---

**Desarrollado con ❤️ para demostrar la arquitectura en capas con Django**
