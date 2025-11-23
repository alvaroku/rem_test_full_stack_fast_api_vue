# Frontend - Sistema KYC Vue 3

Esta es la interfaz de usuario del sistema KYC construida con Vue 3, TypeScript, Vite y Tailwind CSS.

## Requisitos Previos

- Node.js 24.11.0 (recomendado)

## Tecnologías

- **Vue 3** - Framework frontend progresivo
- **TypeScript** - Tipado estático para JavaScript
- **Vite** - Herramienta de desarrollo rápida
- **Tailwind CSS** - Framework CSS utility-first
- **Vue Router** - Enrutamiento para aplicaciones SPA

## Configuración del Proyecto

### 1. Verificar Versión de Node.js

```powershell
# Verificar que tienes Node.js instalado
node -v
# Debería mostrar v24.11.0 o superior

npm -v
# Verificar versión de npm
```

### 2. Instalar Dependencias

```powershell
# Instalar todas las dependencias del proyecto
npm install
```

### 3. Configuración del Entorno

```powershell
# Copiar archivo de configuración de ejemplo
copy .env.example .env

# Editar .env si es necesario para configurar la URL del backend
# VITE_API_BASE_URL=http://localhost:8000
```

### 4. Levantar Servidor de Desarrollo

```powershell
# Iniciar servidor de desarrollo con recarga automática
npm run dev
```

## Acceso a la Aplicación

Una vez iniciado el servidor de desarrollo:

- **Aplicación Frontend**: http://localhost:5173
- **Modo de desarrollo**: Recarga automática habilitada

## Estructura del Proyecto

```
frontend/
├── src/
│   ├── components/          # Componentes reutilizables
│   ├── pages/              # Páginas de la aplicación
│   │   ├── RequestsList.vue    # Lista de solicitudes
│   │   ├── RequestCreate.vue   # Crear nueva solicitud
│   │   └── RequestDetail.vue   # Detalle de solicitud
│   ├── router/             # Configuración de rutas
│   ├── assets/             # Recursos estáticos
│   ├── api.ts             # Cliente HTTP para API
│   ├── App.vue            # Componente principal
│   └── main.ts            # Punto de entrada
├── public/                 # Archivos públicos
├── .env                   # Variables de entorno
├── package.json           # Dependencias y scripts
└── vite.config.ts         # Configuración de Vite
```

## Scripts Disponibles

```powershell
# Desarrollo con recarga automática
npm run dev
```

## Características

- **Interfaz responsiva**: Adaptada para desktop y móvil
- **Gestión de estado**: Reactivo con Vue 3
- **Tipado fuerte**: TypeScript en toda la aplicación
- **Estilos modernos**: Tailwind CSS para diseño rápido
- **Navegación SPA**: Vue Router para enrutamiento
- **Hot Reload**: Desarrollo rápido con Vite

### Variables de Entorno
```bash
VITE_API_BASE_URL=http://localhost:8000
```