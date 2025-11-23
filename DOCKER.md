# Docker Setup - Sistema KYC

## Levantar el Sistema

```bash
docker-compose up --build
```

## URLs de Acceso

- **Frontend**: http://localhost:5173
- **Backend**: http://localhost:8000

## Variables de Entorno

### PostgreSQL
- **Usuario**: postgres
- **Contraseña**: 2305  
- **Base de datos**: test_rem_db
- **Puerto**: 5432

### Backend FastAPI
- **Puerto**: 8000
- **DATABASE_URL**: postgresql://postgres:2305@db:5432/test_rem_db

### Frontend Vue 3
- **Puerto**: 5173
- **VITE_API_BASE_URL**: http://localhost:8000/api


