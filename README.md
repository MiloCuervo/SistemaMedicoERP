# Sistema ERP Médico - Documentación Técnica del Backend

## 📋 Tabla de Contenidos

1. [Descripción General](#descripción-general)
2. [Arquitectura del Sistema](#arquitectura-del-sistema)
3. [Estructura del Proyecto](#estructura-del-proyecto)
4. [Aplicaciones Backend](#aplicaciones-backend)
5. [Modelos de Datos](#modelos-de-datos)
6. [Autenticación y Control de Acceso](#autenticación-y-control-de-acceso)
7. [APIs y Rutas](#apis-y-rutas)
8. [Requisitos del Sistema](#requisitos-del-sistema)
9. [Configuración e Instalación](#configuración-e-instalación)
10. [Flujos de Negocio](#flujos-de-negocio)
11. [Roadmap del Desarrollo](#roadmap-del-desarrollo)

---

## 🏥 Descripción General

**Sistema ERP Médico Integral** es una plataforma empresarial especializada en la gestión completa de operaciones médicas y administrativas. El sistema está diseñado con arquitectura modular para facilitar la escalabilidad, mantenibilidad y extensión funcional.

### Objetivo Principal

Proporcionar una solución integral que permita a centros médicos, clínicas y hospitales:
- Gestionar pacientes, proveedores y administrativos
- Controlar inventario de materiales y medicamentos
- Administrar compras y ventas
- Registrar transacciones contables
- Generar reportes analíticos
- Implementar control de acceso granular basado en roles

### Características Clave

✅ **Autenticación Robusta**: Sistema de usuarios con contraseñas encriptadas  
✅ **Control de Acceso Basado en Roles (RBAC)**: Permisos granulares por módulo  
✅ **Base de Datos Relacional**: Diseño normalizado con SQLite (desarrollo) / PostgreSQL (producción)  
✅ **Interfaz Web Responsive**: Bootstrap 5 para accesibilidad en múltiples dispositivos  
✅ **Gestión de Sesiones**: Manejo seguro de sesiones de usuario  
✅ **Sistema de Roles Flexibles**: Asignación múltiple de roles por usuario  

---

## 🏗️ Arquitectura del Sistema

### Patrón de Arquitectura

```
┌─────────────────────────────────────────────────────────┐
│                    Capa de Presentación                  │
│         (Templates HTML - Django Templates)              │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│                    Capa de Aplicación                    │
│     (Vistas Django - Lógica de Negocio)                 │
│  ┌──────────────────┐        ┌──────────────────┐       │
│  │   Core App       │        │   Users App      │       │
│  │  (Dashboard)     │        │  (Auth/Roles)    │       │
│  └──────────────────┘        └──────────────────┘       │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│              Capa de Datos (Modelos ORM)                 │
│    ┌────────────┐  ┌────────┐  ┌──────────────┐         │
│    │   Users    │  │ Roles  │  │ UserRoles    │         │
│    └────────────┘  └────────┘  └──────────────┘         │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│         Capa de Persistencia (Interfaz BD)              │
│      SQLite3 (Desarrollo) / PostgreSQL (Producción)     │
└─────────────────────────────────────────────────────────┘
```

### Stack Tecnológico

| Componente | Versión | Descripción |
|-----------|---------|------------|
| **Django** | 6.0.4 | Framework web backend |
| **Python** | 3.x | Lenguaje de programación |
| **SQLite3** | 3.x | Base de datos (desarrollo) |
| **Bootstrap** | 5.x | Framework CSS (frontend) |
| **PostgreSQL** | 13+ | Base de datos (producción) |

---

## 📁 Estructura del Proyecto

```
erp_project/                          # Raíz del proyecto
│
├── manage.py                         # Script de administración Django
├── db.sqlite3                        # Base de datos SQLite (desarrollo)
├── README.md                         # Este archivo
│
├── erp_project/                      # Configuración del proyecto
│   ├── __init__.py                   # Inicializador de paquete
│   ├── settings.py                   # Configuración global del proyecto
│   ├── urls.py                       # Rutas principales del proyecto
│   ├── asgi.py                       # Interfaz ASGI para servidores async
│   └── wsgi.py                       # Interfaz WSGI para servidores productivos
│
├── users/                            # Aplicación de Gestión de Usuarios
│   ├── __init__.py                   # Inicializador de paquete
│   ├── models.py                     # Modelos ORM (User, Role, UserRole)
│   ├── views.py                      # Vistas (login_view, logout_view)
│   ├── urls.py                       # Rutas de la aplicación users
│   ├── forms.py                      # Formularios (LoginForm)
│   ├── admin.py                      # Configuración del panel de administración
│   ├── apps.py                       # Configuración de la aplicación
│   ├── tests.py                      # Suite de pruebas unitarias
│   ├── migrations/                   # Migraciones de BD
│   │   ├── __init__.py               # Inicializador
│   │   └── 0001_initial.py           # Migración inicial
│   └── templates/users/              # Plantillas HTML
│       └── login.html                # Formulario de login
│
├── core/                             # Aplicación Principal del ERP
│   ├── __init__.py                   # Inicializador de paquete
│   ├── models.py                     # Modelos de negocio (vacío - pendiente)
│   ├── views.py                      # Vistas (dashboard_view)
│   ├── urls.py                       # Rutas de la aplicación core
│   ├── admin.py                      # Configuración del panel de administración
│   ├── apps.py                       # Configuración de la aplicación
│   ├── tests.py                      # Suite de pruebas unitarias
│   ├── migrations/                   # Migraciones de BD
│   │   └── __init__.py               # Inicializador
│   └── templates/core/               # Plantillas HTML
│       └── dashboard.html            # Panel principal del sistema
```

---

## 🔧 Aplicaciones Backend

### 1. **Aplicación: USERS** (Gestión de Usuarios y Autenticación)

#### Propósito
Gestionar la autenticación, autorización y administración de usuarios del sistema, incluyendo un sofisticado sistema de roles y permisos granulares.

#### Responsabilidades
- ✅ Autenticación de usuarios (login/logout)
- ✅ Gestión de roles y permisos
- ✅ Asignación de múltiples roles por usuario
- ✅ Validación de credenciales
- ✅ Manejo de sesiones

#### Modelos Principales

**Usuario (User)**
```
Hereda de: AbstractUser (Django)
Tabla BD: 'users'
Campos:
  - user_id (AutoField, PK)
  - username (CharField, único, máx 150 caracteres)
  - password (CharField, encriptado, máx 128 caracteres)
  - email (heredado de AbstractUser)
  - first_name (heredado de AbstractUser)
  - last_name (heredado de AbstractUser)
  - is_active (heredado de AbstractUser)
  - is_staff (heredado de AbstractUser)
  - date_joined (heredado de AbstractUser)

Relaciones:
  - OneToMany con UserRole
  - ManyToMany indirecta con Role a través de UserRole

Métodos importantes:
  - __str__(): Retorna el nombre de usuario
  - get_roles(): Obtiene todas las roles del usuario
  - has_permission(module): Verifica permisos en un módulo
```

**Rol (Role)**
```
Tabla BD: 'roles'
Campos:
  - id (AutoField, PK)
  - role_name (CharField, único, máx 50 caracteres)
  - customers (IntegerField, PERMISSION_CHOICES: 0-2)
  - suppliers (IntegerField, PERMISSION_CHOICES: 0-2)
  - materials (IntegerField, PERMISSION_CHOICES: 0-2)
  - purchases (IntegerField, PERMISSION_CHOICES: 0-2)
  - sales (IntegerField, PERMISSION_CHOICES: 0-2)
  - inventory (IntegerField, PERMISSION_CHOICES: 0-2)
  - accounting (IntegerField, PERMISSION_CHOICES: 0-2)
  - reporting (IntegerField, PERMISSION_CHOICES: 0-2)

Permisos Disponibles:
  - 0: Sin acceso
  - 1: Solo lectura (View only)
  - 2: Crear y modificar (Create and modify)

Relaciones:
  - OneToMany con UserRole

Métodos importantes:
  - __str__(): Retorna el nombre del rol
```

**AsignacionRolUsuario (UserRole)**
```
Tabla BD: 'user_roles'
Campos:
  - id (AutoField, PK)
  - user (ForeignKey → User, ON_DELETE CASCADE)
  - role (ForeignKey → Role, ON_DELETE CASCADE)

Restricciones:
  - unique_together: (user_id, role_id)
  - Un usuario + rol no puede asignarse dos veces

Relaciones:
  - ManyToOne con User
  - ManyToOne con Role

Métodos importantes:
  - __str__(): Retorna formato "usuario - rol"
```

#### Vistas (Views)

**login_view (POST/GET)**
```
URL: /users/login/
Método HTTP: GET, POST
Autenticación requerida: No
Parámetros POST:
  - username: Nombre de usuario
  - password: Contraseña

Flujo:
  1. Si usuario ya está autenticado → redirige a dashboard
  2. Si POST válido:
     - Autentica credenciales
     - Si es válido → login y redirige a dashboard
     - Si es inválido → muestra error "Invalid username or password"
  3. Si GET → muestra formulario de login

Respuesta:
  - Exitosa: Redirige a /core/dashboard/
  - Fallida: Muestra template con errores (users/login.html)
```

**logout_view (GET)**
```
URL: /users/logout/
Método HTTP: GET
Autenticación requerida: Sí (@login_required)
Parámetros: Ninguno

Flujo:
  1. Valida que usuario esté autenticado
  2. Destruye sesión del usuario
  3. Muestra mensaje de éxito
  4. Redirige a /users/login/

Respuesta:
  - Exitosa: Redirige a login con mensaje de éxito
  - Sin autenticación: Redirige a /users/login/ (LOGIN_URL)
```

#### Formularios (Forms)

**LoginForm (AuthenticationForm)**
```
Hereda de: Django AuthenticationForm
Campos:
  - username (CharField)
    Atributos: class='form-control', placeholder='Enter your Username'
  - password (PasswordInput)
    Atributos: class='form-control', placeholder='Enter your Password'

Validaciones:
  - Campo requerido: username y password
  - username: máximo 150 caracteres
  - password: máximo 128 caracteres

Estilos:
  - Bootstrap 5 classes para diseño responsive
```

#### Rutas (URLs)

| Ruta | Vista | Método | Autenticación |
|------|-------|--------|---------------|
| `/users/login/` | login_view | GET, POST | No |
| `/users/logout/` | logout_view | GET | Sí |

---

### 2. **Aplicación: CORE** (Núcleo del Sistema - Dashboard)

#### Propósito
Proporcionar la interfaz central del sistema ERP, agregando información de usuario, roles y permisos para que cada usuario vea solo lo que puede acceder según sus permisos.

#### Responsabilidades
- ✅ Mostrar dashboard personalizado por usuario
- ✅ Visualizar permisos del usuario por módulo
- ✅ Proporcionar punto de acceso a los módulos permitidos
- ✅ Gestionar la experiencia de usuario autenticada
- ✅ Agregar información de roles del usuario

#### Modelos Principales

*Actualmente sin modelos propios. Utiliza modelos de users para agregar datos.*

**Modelos relacionados utilizados:**
- User (de users.models)
- UserRole (de users.models)
- Role (de users.models)

#### Vistas (Views)

**dashboard_view (GET)**
```
URL: /core/dashboard/
Método HTTP: GET
Autenticación requerida: Sí (@login_required)
Parámetros GET: Ninguno

Flujo de Procesamiento:
  1. Valida que usuario esté autenticado
  2. Obtiene todos los UserRole del usuario:
     user_roles = UserRole.objects.filter(user=request.user)
  
  3. Inicializa diccionario de permisos con todos en 0:
     permissions = {
       'customers': 0,
       'suppliers': 0,
       'materials': 0,
       'purchases': 0,
       'sales': 0,
       'inventory': 0,
       'accounting': 0,
       'reporting': 0
     }
  
  4. Calcula el permiso máximo por módulo:
     - Itera cada role del usuario
     - Para cada módulo: si permiso > permiso_actual → actualiza
     - Resultado: máximo permiso en cada módulo
  
  5. Prepara contexto para template:
     context = {
       'user': request.user,           # Objeto usuario actual
       'permissions': permissions,      # Dict de permisos máximos
       'roles': ['role_name', ...]     # Lista de nombres de roles
     }
  
  6. Renderiza template con contexto

Lógica de Permisos:
  - Si usuario tiene múltiples roles
  - En cada módulo se toma el PERMISO MÁXIMO
  - Ejemplo: Si tiene rol A (view=1) y rol B (create=2) en customers
    → customers: 2 (permiso máximo)

Respuesta:
  - Exitosa: Renderiza core/dashboard.html con contexto
  - Sin autenticación: Redirige a /users/login/ (LOGIN_URL)

Contexto Template:
  {
    'user': User object,
    'permissions': {
      'customers': 0-2,
      'suppliers': 0-2,
      ...
    },
    'roles': ['Admin', 'Doctor', ...]
  }
```

#### Rutas (URLs)

| Ruta | Vista | Método | Autenticación |
|------|-------|--------|---------------|
| `/core/dashboard/` | dashboard_view | GET | Sí |

---

## 📊 Modelos de Datos

### Diagrama Entidad-Relación (ERD)

```
┌─────────────────────┐         ┌──────────────────┐
│      User           │         │      Role        │
├─────────────────────┤         ├──────────────────┤
│ PK user_id          │         │ PK id            │
│    username    (UQ) │         │    role_name (UQ)│
│    password         │         │    customers     │
│    email            │         │    suppliers     │
│    first_name       │         │    materials     │
│    last_name        │         │    purchases     │
│    is_active        │         │    sales         │
│    is_staff         │         │    inventory     │
│    date_joined      │         │    accounting    │
│                     │         │    reporting     │
└──────────┬──────────┘         └────────┬─────────┘
           │                             │
           │        ┌──────────────────┐ │
           │        │   UserRole       │ │
           │        ├──────────────────┤ │
           │        │ PK id            │ │
           └───FK───│ user_id          │ │
                    │ role_id          ├─┘
                    │ UQ(user_id,role) │
                    └──────────────────┘

Relaciones:
  User (1) ──── (*) UserRole
  Role (1) ──── (*) UserRole
  
  User (1) ──── (*) Role (vía UserRole)
  Role (1) ──── (*) User (vía UserRole)
```

### Esquema de Permisos

```
Módulos del Sistema (8 total):
┌─────────────────────────────────────────────────┐
│ Nivel de Permiso por Módulo:                    │
├─────────────────────────────────────────────────┤
│ 0: Sin acceso                                    │
│ 1: Solo lectura (View only)                      │
│ 2: Crear y modificar (Create and modify)        │
├─────────────────────────────────────────────────┤
│ Módulos Disponibles:                            │
│ • Customers (Pacientes/Clientes)                │
│ • Suppliers (Proveedores)                       │
│ • Materials (Materiales/Medicamentos)           │
│ • Purchases (Compras)                           │
│ • Sales (Ventas/Consultas)                      │
│ • Inventory (Inventario)                        │
│ • Accounting (Contabilidad)                     │
│ • Reporting (Reportes)                          │
└─────────────────────────────────────────────────┘
```

---

## 🔐 Autenticación y Control de Acceso

### Flujo de Autenticación

```
1. ACCESO INICIAL
   ↓
   Usuario navega a http://localhost:8000/users/login/
   ↓
   LoginForm mostrado en users/login.html
   ↓
   
2. CREDENCIALES
   ↓
   Usuario ingresa username + password
   ↓
   Formulario POST a /users/login/
   ↓
   
3. VALIDACIÓN
   ↓
   authenticate(username=username, password=password)
   ↓
   ├─→ Credenciales válidas
   │   ↓
   │   login(request, user)  # Crea sesión
   │   ↓
   │   redirect('/core/dashboard/')
   │
   └─→ Credenciales inválidas
       ↓
       Muestra error "Invalid username or password"
       ↓
       Mostrar formulario nuevamente
```

### Modelo de Control de Acceso Basado en Roles (RBAC)

#### Proceso de Resolución de Permisos

```
1. Usuario LOGUEADO accede a /core/dashboard/

2. @login_required decorator:
   ├─→ ¿Usuario autenticado?
   ├─→ Sí: Continúa
   └─→ No: Redirige a LOGIN_URL (/users/login/)

3. dashboard_view obtiene permisos:
   
   user_roles = UserRole.objects.filter(user=request.user)
   # Ejemplo: Usuario tiene 2 roles
   
   Para cada módulo:
   
   Rol 1 (Admin)          Rol 2 (Doctor)
   ├─ Customers: 2        ├─ Customers: 1
   ├─ Materials: 2        ├─ Materials: 1
   ├─ Sales: 2            ├─ Sales: 2
   └─ Accounting: 0       └─ Accounting: 0
   
   PERMISO MÁXIMO POR MÓDULO:
   ├─ Customers: max(2, 1) = 2 ✅ Crear y modificar
   ├─ Materials: max(2, 1) = 2 ✅ Crear y modificar
   ├─ Sales: max(2, 2) = 2 ✅ Crear y modificar
   └─ Accounting: max(0, 0) = 0 ❌ Sin acceso

4. Contexto enviado al template:
   {
     'user': <Usuario>,
     'permissions': {
       'customers': 2,
       'materials': 2,
       'sales': 2,
       'accounting': 0,
       ...
     },
     'roles': ['Admin', 'Doctor']
   }

5. Template renderiza solo los módulos permitidos
```

#### Estrategia de Seguridad

| Capa | Mecanismo | Descripción |
|------|-----------|------------|
| **Autenticación** | Django User Model | Validación de credenciales |
| **Sesiones** | Django Session Framework | Mantenimiento de contexto autenticado |
| **Autorización** | @login_required decorator | Validación de acceso autenticado |
| **Control de Acceso** | RBAC (Roles y Permisos) | Permisos granulares por módulo |
| **Contraseñas** | PBKDF2 SHA256 (Django) | Encriptación de contraseñas |
| **CSRF Protection** | Django CSRF middleware | Protección contra CSRF en formularios |

---

## 🔌 APIs y Rutas

### Estructura de Rutas

```
http://localhost:8000/
│
├── /users/
│   ├── login/          [GET, POST]   → LoginForm / Autenticación
│   └── logout/         [GET]         → Cierre de sesión
│
└── /core/
    └── dashboard/      [GET]         → Panel principal (requiere auth)

└── /admin/             [Configuración Django Admin]
```

### Tabla de Endpoints

| Endpoint | Método | Autenticación | Parámetros | Respuesta | Descripción |
|----------|--------|---------------|-----------|-----------|-------------|
| `/users/login/` | GET | No | - | HTML (formulario) | Mostrar formulario de login |
| `/users/login/` | POST | No | username, password | HTML/Redirect | Procesar autenticación |
| `/users/logout/` | GET | Sí | - | Redirect | Cerrar sesión y redirigir |
| `/core/dashboard/` | GET | Sí | - | HTML | Mostrar dashboard personalizado |

### Códigos de Estado HTTP Esperados

```
✅ 200 OK
   - GET /users/login/ (formulario)
   - GET /core/dashboard/ (con sesión válida)

✅ 302 Found (Redirect)
   - POST /users/login/ (exitoso)
   - GET /users/logout/
   - GET /core/dashboard/ (sin autenticación → /users/login/)

⚠️ 403 Forbidden
   - GET /core/dashboard/ (sin autenticación)

⚠️ 404 Not Found
   - Rutas no definidas

⚠️ 405 Method Not Allowed
   - Método HTTP no permitido en endpoint
```

---

## 📋 Requisitos del Sistema

### Requisitos Mínimos del Servidor

```
Procesador: Intel Core i5 o equivalente (2.0 GHz mínimo)
RAM: 4 GB (8 GB recomendado)
Almacenamiento: 50 GB SSD (mínimo)
SO: Windows Server 2016+, Linux (Ubuntu 18.04+), macOS 10.14+
```

### Dependencias de Desarrollo

```
Python 3.8+
pip (gestor de paquetes Python)
virtualenv (aislamiento de entorno)
Git (control de versiones)
```

### Dependencias de Producción

```
Gunicorn 20.1.0+ (servidor WSGI)
PostgreSQL 13+ (base de datos)
Nginx 1.18+ (servidor web)
Supervisor (gestor de procesos)
Redis 6.0+ (caché - opcional)
```

---

## ⚙️ Configuración e Instalación

### 1. Clonar el Repositorio

```bash
git clone <repository_url>
cd Django
```

### 2. Crear Entorno Virtual

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar Variables de Entorno

Crear archivo `.env` en la raíz:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
# Para producción:
# DATABASE_URL=postgresql://user:password@localhost:5432/erp_db
```

### 5. Realizar Migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Crear Superusuario

```bash
python manage.py createsuperuser
```

Ingresa:
- Username: admin
- Email: admin@example.com
- Password: (tu contraseña segura)

### 7. Crear Roles Iniciales

Opción A - Vía shell Django:

```bash
python manage.py shell
```

```python
from users.models import Role

# Crear rol Admin
admin_role = Role.objects.create(
    role_name='Admin',
    customers=2,
    suppliers=2,
    materials=2,
    purchases=2,
    sales=2,
    inventory=2,
    accounting=2,
    reporting=2
)

# Crear rol Doctor
doctor_role = Role.objects.create(
    role_name='Doctor',
    customers=2,
    suppliers=0,
    materials=1,
    purchases=0,
    sales=2,
    inventory=1,
    accounting=0,
    reporting=1
)

# Crear rol Recepcionista
receptionist_role = Role.objects.create(
    role_name='Receptionist',
    customers=2,
    suppliers=0,
    materials=0,
    purchases=0,
    sales=1,
    inventory=0,
    accounting=0,
    reporting=0
)
```

Opción B - Vía Django Admin:

```bash
python manage.py runserver
# Navega a http://localhost:8000/admin/
# Login con superusuario
# Ir a Roles y crear manualmente
```

### 8. Asignar Roles a Usuario

```bash
python manage.py shell
```

```python
from users.models import User, Role, UserRole

# Obtener usuario
user = User.objects.get(username='admin')

# Obtener rol
admin_role = Role.objects.get(role_name='Admin')

# Asignar rol
UserRole.objects.create(user=user, role=admin_role)
```

### 9. Ejecutar Servidor de Desarrollo

```bash
python manage.py runserver
```

Acceder a: http://localhost:8000/users/login/

---

## 🔄 Flujos de Negocio

### Flujo 1: Inicio de Sesión - Perspectiva Técnica

```
┌─────────────────────────────────────────────────────────────┐
│                    FLUJO DE LOGIN                           │
└─────────────────────────────────────────────────────────────┘

FASE 1: PRESENTACIÓN
├─ GET /users/login/
├─ @login_required validator: ¿Usuario logueado?
├─ NO → continúa
├─ Renderiza: users/login.html
└─ Muestra: LoginForm con campos username/password

FASE 2: CAPTURA DE CREDENCIALES
├─ Usuario completa formulario
├─ Usuario hace click en "Login"
├─ POST /users/login/
├─ Payload: {'username': '...', 'password': '...', 'csrfmiddlewaretoken': '...'}
└─ Django recibe request

FASE 3: VALIDACIÓN DEL FORMULARIO
├─ LoginForm.is_valid() ejecuta:
│  ├─ Validación de campos requeridos
│  ├─ Limpieza de datos (cleaned_data)
│  └─ Retorna: True/False
├─ Si NO válido:
│  ├─ messages.error(request, 'Please correct the errors below.')
│  ├─ Renderiza: users/login.html (con errores)
│  └─ Usuario ve: campos marcados, mensajes de error
└─ Si válido: continúa FASE 4

FASE 4: AUTENTICACIÓN DE CREDENCIALES
├─ Extrae: username = form.cleaned_data.get('username')
├─ Extrae: password = form.cleaned_data.get('password')
├─ authenticate(request, username=username, password=password)
│  ├─ Busca User donde username coincide
│  ├─ Valida: password con hash almacenado
│  └─ Retorna: User object / None
├─ Si user is None:
│  ├─ Credenciales inválidas
│  ├─ messages.error(request, 'Invalid username or password.')
│  ├─ Renderiza: users/login.html
│  └─ Usuario ve: mensaje de error, formulario limpio
└─ Si user is not None: continúa FASE 5

FASE 5: CREACIÓN DE SESIÓN
├─ login(request, user)
│  ├─ Crea sesión en session store
│  ├─ Session key: UUID único
│  ├─ Almacena: user.id, timestamp, IP
│  ├─ Genera: session cookie
│  └─ Envía cookie al navegador
├─ redirect('dashboard')
├─ URL name resolución: 'dashboard' → '/core/dashboard/'
└─ HTTP response: 302 Found, Location: /core/dashboard/

FASE 6: REDIRECCIÓN
├─ Navegador recibe: 302 + Set-Cookie
├─ Navegador almacena: session cookie
├─ Navegador realiza: GET /core/dashboard/
└─ continúa FLUJO DASHBOARD
```

### Flujo 2: Acceso al Dashboard - Perspectiva Técnica

```
┌─────────────────────────────────────────────────────────────┐
│                FLUJO DE DASHBOARD                           │
└─────────────────────────────────────────────────────────────┘

FASE 1: SOLICITUD
├─ GET /core/dashboard/
├─ Cookie incluida: session=<session_key>
└─ Django middleware recibe request

FASE 2: AUTENTICACIÓN (Middleware)
├─ SessionMiddleware:
│  ├─ Extrae: session key de cookie
│  ├─ Busca: sesión en store
│  ├─ Carga: user.id de sesión
│  └─ Asigna: request.user = User object / AnonymousUser
├─ Si sesión expirada:
│  ├─ request.user = AnonymousUser
│  └─ request.user.is_authenticated = False
└─ Si sesión válida:
   ├─ request.user = User object
   └─ request.user.is_authenticated = True

FASE 3: VERIFICACIÓN DE AUTORIZACIÓN
├─ @login_required decorator ejecuta:
│  ├─ if not request.user.is_authenticated:
│  ├─ Sí: redirect(LOGIN_URL = '/users/login/')
│  ├─ No: continúa
│  └─ return dashboard_view(request)
└─ dashboard_view es invocado

FASE 4: PROCESAMIENTO DE VISTA
├─ user_roles = UserRole.objects.filter(user=request.user)
│  └─ SQL: SELECT * FROM user_roles WHERE user_id = ?
├─ permissions = {'customers': 0, 'suppliers': 0, ...}
├─ FOR cada user_role en user_roles:
│  ├─ role = user_role.role
│  ├─ FOR cada module en permissions.keys():
│  │  ├─ current_perm = getattr(role, module)
│  │  ├─ IF current_perm > permissions[module]:
│  │  │  └─ permissions[module] = current_perm
│  │  └─ (toma permiso máximo)
│  └─ (siguiente rol)
│
├─ roles_list = [ur.role.role_name for ur in user_roles]
│  └─ ['Admin', 'Doctor']
│
└─ context = {
     'user': request.user,
     'permissions': permissions,
     'roles': roles_list
   }

FASE 5: RENDERIZACIÓN DE TEMPLATE
├─ render(request, 'core/dashboard.html', context)
├─ Django templates:
│  ├─ {{ user.username }} → "admin"
│  ├─ {{ roles|join:", " }} → "Admin, Doctor"
│  ├─ FOR permiso en permissions.items():
│  │  ├─ IF permiso.value > 0:
│  │  │  └─ Mostrar módulo en UI
│  │  └─ ELSE: Ocultar módulo
│  └─ (renderiza HTML)
│
└─ HTML generado: (documento HTML completo)

FASE 6: RESPUESTA
├─ HTTP 200 OK
├─ Content-Type: text/html
├─ Body: HTML del dashboard
└─ Navegador renderiza: Página del dashboard
```

### Flujo 3: Cierre de Sesión

```
┌─────────────────────────────────────────────────────────────┐
│                   FLUJO DE LOGOUT                           │
└─────────────────────────────────────────────────────────────┘

FASE 1: SOLICITUD
├─ GET /users/logout/
├─ Cookie incluida: session=<session_key>
└─ Django middleware autentica usuario

FASE 2: VERIFICACIÓN
├─ @login_required:
│  ├─ if request.user.is_authenticated:
│  ├─ Sí: continúa logout_view
│  └─ No: redirect('/users/login/')
└─ logout_view es invocado

FASE 3: DESTRUCCIÓN DE SESIÓN
├─ logout(request) ejecuta:
│  ├─ Busca sesión por session_key
│  ├─ Elimina: sesión del store
│  ├─ request.user = AnonymousUser
│  └─ (sesión completamente destruida)
│
├─ messages.success(request, 'You have been logged out successfully.')
│  └─ Agrega mensaje a messages framework
│
└─ redirect('login') → '/users/login/'

FASE 4: REDIRECCIÓN
├─ HTTP 302 Found
├─ Location: /users/login/
├─ Cookie: Set-Cookie: sessionid=; Max-Age=0
│  └─ (browser elimina cookie)
└─ Navegador realiza GET /users/login/

FASE 5: DISPLAY DE LOGIN
├─ GET /users/login/ (sin sesión)
├─ request.user.is_authenticated = False
├─ render: users/login.html
├─ messages.success visible en template
└─ Usuario ve: "You have been logged out successfully."
```

---

## 🛣️ Roadmap del Desarrollo

### **Fase 1: Fundamento (Actual) ✅**

**Estado: EN PROGRESO**

Hitos completados:
- ✅ Configuración base de Django 6.0.4
- ✅ Aplicación de usuarios con autenticación
- ✅ Sistema de roles y permisos
- ✅ Dashboard principal
- ✅ Control de acceso RBAC

Tareas pendientes:
- 🔄 Integración con base de datos PostgreSQL
- 🔄 Tests unitarios e integración
- 🔄 Documentación de API REST
- 🔄 CI/CD pipeline

---

### **Fase 2: Módulo de Gestión Médica (Q2 2026)**

Módulos a desarrollar:

**A. Gestión de Pacientes**
- Crear, leer, actualizar, eliminar (CRUD) pacientes
- Historial médico por paciente
- Contacto de emergencia
- Seguros médicos
- Alergias y condiciones preexistentes

**B. Gestión de Consultas**
- Agenda de consultas
- Registro de citas
- Estado de consulta (pendiente, completada, cancelada)
- Notas médicas por consulta
- Prescripciones

**C. Gestión de Tratamientos**
- Registro de tratamientos médicos
- Seguimiento de tratamientos
- Resultados de tratamientos
- Historial de tratamientos

---

### **Fase 3: Módulo de Inventario (Q3 2026)**

Funcionalidades:

**A. Gestión de Materiales/Medicamentos**
- Catálogo de materiales
- Stock disponible
- Lotes y vencimientos
- Proveedores de materiales

**B. Gestión de Inventario**
- Movimientos de entrada/salida
- Alertas de stock bajo
- Órdenes de reabastecimiento
- Auditoría de inventario

---

### **Fase 4: Módulo Contable (Q4 2026)**

Funcionalidades:

**A. Gestión Contable**
- Registro de ingresos
- Registro de egresos
- Plan de cuentas
- Conciliaciones bancarias
- Reportes contables

---

### **Fase 5: Módulo de Reportes (Q1 2027)**

Funcionalidades:

**A. Reportes Médicos**
- Reporte de consultas por período
- Estadísticas de pacientes
- Análisis de tratamientos

**B. Reportes Administrativos**
- Movimiento de inventario
- Estado contable
- Análisis de ventas
- Indicadores de desempeño

---

### **Fase 6: Optimizaciones y Despliegue (Q2 2027)**

- ✅ Migración a producción
- ✅ Implementación de caché con Redis
- ✅ Optimización de consultas a BD
- ✅ Monitoreo y logging
- ✅ Backup y recuperación de datos
- ✅ Seguridad en producción

---

## 📝 Configuración de Settings.py

### Configuración Actual de Seguridad

```python
DEBUG = True                    # ⚠️ CAMBIAR A False EN PRODUCCIÓN
SECRET_KEY = '...'              # ⚠️ USAR VARIABLE DE ENTORNO
ALLOWED_HOSTS = []              # ⚠️ CONFIGURAR HOSTS PERMITIDOS

AUTH_USER_MODEL = 'users.User'  # Modelo de usuario personalizado
LOGIN_URL = '/users/login/'     # URL de login por defecto
LOGIN_REDIRECT_URL = '/users/dashboard/'  # Redirección post-login
LOGOUT_REDIRECT_URL = '/users/login/'     # Redirección post-logout
```

### Middleware Activo

```python
django.middleware.security.SecurityMiddleware
django.contrib.sessions.middleware.SessionMiddleware
django.middleware.common.CommonMiddleware
django.middleware.csrf.CsrfViewMiddleware
django.contrib.auth.middleware.AuthenticationMiddleware
django.contrib.messages.middleware.MessageMiddleware
django.middleware.clickjacking.XFrameOptionsMiddleware
```

### Apps Instaladas

```python
INSTALLED_APPS = [
    'django.contrib.admin',         # Admin interface
    'django.contrib.auth',          # Authentication
    'django.contrib.contenttypes',  # Content types
    'django.contrib.sessions',      # Session management
    'django.contrib.messages',      # Messages framework
    'django.contrib.staticfiles',   # Static files
    'core',                         # Core application
    'users',                        # Users application
]
```

---

## 🧪 Testing

### Estructura de Tests (Por Implementar)

```
users/
├── tests.py
│   ├── test_models.py
│   │   ├── UserModelTest
│   │   ├── RoleModelTest
│   │   └── UserRoleModelTest
│   ├── test_views.py
│   │   ├── LoginViewTest
│   │   └── LogoutViewTest
│   └── test_forms.py
│       └── LoginFormTest

core/
├── tests.py
│   ├── test_views.py
│   │   └── DashboardViewTest
│   └── test_permissions.py
│       └── PermissionCalculationTest
```

### Ejecutar Tests

```bash
# Todos los tests
python manage.py test

# Tests específicos de app
python manage.py test users
python manage.py test core

# Tests específicos
python manage.py test users.tests.LoginViewTest

# Con verbosidad
python manage.py test --verbosity=2

# Con coverage (requiere coverage)
coverage run --source='.' manage.py test
coverage report
```

---

## 🔍 Logging y Monitoreo

### Configuración de Logging (Por Implementar)

```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': 'debug.log',
            'formatter': 'verbose',
        },
    },
    'loggers': {
        'users': {
            'handlers': ['file'],
            'level': 'INFO',
            'propagate': True,
        },
        'core': {
            'handlers': ['file'],
            'level': 'INFO',
            'propagate': True,
        },
    },
}
```

---

## 📚 Recursos y Referencias

### Documentación Oficial

- [Django 6.0 Documentation](https://docs.djangoproject.com/en/6.0/)
- [Django Authentication System](https://docs.djangoproject.com/en/6.0/topics/auth/)
- [Django ORM & Models](https://docs.djangoproject.com/en/6.0/topics/db/models/)
- [Django Class-Based Views](https://docs.djangoproject.com/en/6.0/topics/class-based-views/)

### Mejores Prácticas

- [Django Best Practices](https://docs.djangoproject.com/en/6.0/internals/contributing/coding-style/)
- [Securing Django](https://docs.djangoproject.com/en/6.0/topics/security/)
- [Django Performance](https://docs.djangoproject.com/en/6.0/topics/db/optimization/)

### Herramientas Recomendadas

- **Black**: Formateador de código Python
- **Flake8**: Linter de Python
- **Pylint**: Analizador de código Python
- **Pre-commit**: Git hooks para calidad de código

---

## 🤝 Contribución

Para contribuir al proyecto:

1. Crear rama: `git checkout -b feature/nombre-feature`
2. Realizar cambios
3. Ejecutar tests: `python manage.py test`
4. Commit: `git commit -m "feat: descripción clara"`
5. Push: `git push origin feature/nombre-feature`
6. Crear Pull Request

---

## 📄 Licencia

Este proyecto está bajo licencia [MIT/Apache/Otro]. Ver archivo LICENSE.

---

## 📞 Contacto y Soporte

**Equipo de Desarrollo**: [correo del equipo]  
**Gestor de Proyecto**: [correo del PM]  
**Soporte Técnico**: [correo de soporte]

---

## 📖 Historial de Cambios

| Versión | Fecha | Cambios |
|---------|-------|---------|
| 0.1.0 | 2026-04-23 | Implementación inicial: Autenticación y RBAC |
| (Próximo) | TBD | Módulo de gestión médica |

---

## ✅ Checklist de Implementación

### Estado Actual

- [x] Estructura de proyecto Django
- [x] App de usuarios con autenticación
- [x] Modelo de User personalizado
- [x] Sistema de roles y permisos
- [x] Dashboard principal
- [x] Decoradores de autenticación
- [ ] Tests unitarios
- [ ] Documentación de API
- [ ] Integración CI/CD
- [ ] Despliegue a producción
- [ ] Monitoreo y logging
- [ ] Módulo de pacientes
- [ ] Módulo de consultas
- [ ] Módulo de inventario
- [ ] Módulo contable
- [ ] Módulo de reportes

---

## 📞 Preguntas Frecuentes (FAQ)

**P: ¿Cómo cambio la contraseña de un usuario?**  
R: Vía Django Shell:
```python
from users.models import User
user = User.objects.get(username='username')
user.set_password('nueva_contraseña')
user.save()
```

**P: ¿Cómo agrego un nuevo módulo de permisos?**  
R: Editar modelo Role en users/models.py, agregar campo nuevo, crear migración.

**P: ¿Cómo reseteo la base de datos?**  
R: `python manage.py flush` (borra datos pero mantiene estructura)

**P: ¿Cuál es la mejor forma de debuggear vistas?**  
R: Usar `print()` o `import pdb; pdb.set_trace()` en views.py

---

## 🚀 Próximos Pasos

1. **Implementar Tests**: Crear suite de pruebas para usuarios y permisos
2. **Añadir Validaciones**: Validaciones adicionales en formularios y modelos
3. **Crear Módulo de Pacientes**: Primera funcionalidad médica
4. **Implementar API REST**: Exponer funcionalidades vía DRF
5. **Desplegar a Producción**: Setup con PostgreSQL, Gunicorn, Nginx

---

## 📊 Estadísticas del Proyecto

```
Versión: 0.1.0 (Pre-release)
Estado: En Desarrollo Activo
Líneas de Código: ~800 LoC
Cobertura de Tests: 0% (Por implementar)
Documentación: 100%
Django Version: 6.0.4
Python Version: 3.8+
```

---

*Documento generado: 23 de Abril de 2026*  
*Última actualización: 23 de Abril de 2026*  
*Mantenedor: Equipo de Desarrollo*

---

**© 2026 Sistema ERP Médico. Todos los derechos reservados.**
