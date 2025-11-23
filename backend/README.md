# Backend - Servicio FastAPI KYC

Este es el backend del sistema KYC construido con FastAPI y PostgreSQL.

## Configuración del Proyecto

### 1. Configurar Base de Datos

Asegúrate de que PostgreSQL esté ejecutándose

### 2. Configurar Entorno Virtual (RECOMENDADO)

```powershell
# Crear entorno virtual
cd backend
py -m venv .venv
.\.venv\Scripts\activate

# Verificar que el entorno virtual esté activo
# Deberías ver (.venv) en tu línea de comandos
```
### 3. Instalar Dependencias

```powershell
# Instalar todas las dependencias
py -m pip install -r requirements.txt
```

### 4. Configuración del Entorno

```powershell
# Copiar archivo de configuración de ejemplo
copy .env.example .env

# Editar .env con tu configuración de PostgreSQL
# DATABASE_URL=postgresql://kyc_user:kyc_password@localhost/kyc_db
```

### 5. Levantar el Servidor FastAPI

```powershell
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

## Estructura del Proyecto

```
backend/
├── app/
│   ├── main.py          # Aplicación principal de FastAPI
│   ├── models.py        # Modelos de datos SQLModel  
│   ├── routes.py        # Rutas y endpoints de la API
│   ├── crud.py          # Operaciones de base de datos
│   ├── rules.py         # Motor de reglas y puntuación de riesgo
│   ├── db.py           # Configuración de base de datos
│   └── config.py       # Configuración de la aplicación
├── .env                # Variables de entorno (crear desde .env.example)
├── requirements.txt    # Dependencias de Python
└── README.md          # Este archivo
```

## Endpoints Principales

- `GET /api/requests` - Listar solicitudes de verificación
- `POST /api/requests` - Crear nueva solicitud
- `GET /api/requests/{id}` - Obtener solicitud específica  
- `PATCH /api/requests/{id}/status` - Actualizar estado de solicitud

## Características

- **Auto-creación de tablas**: Las tablas se crean automáticamente al iniciar
- **Motor de reglas**: Sistema de puntuación de riesgo integrado
- **CORS habilitado**: Configurado para desarrollo con frontend

### Variables de Entorno Importantes
```bash
DATABASE_URL=postgresql://usuario:password@localhost/kyc_db
```



