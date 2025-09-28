# Sistema de Gestión de Productos de Panadería (FastAPI + PostgreSQL)

Requisitos del ejercicio:
- CRUD de productos con validaciones
- PostgreSQL, SQLAlchemy (ORM) y Alembic (migraciones)
- Docker Compose funcionando
- Documentación en `/docs`
- Tests con Pytest (100% de endpoints básicos)
- Makefile con atajos

## Ejecutar con Docker
```bash
cp .env.sample .env
docker compose up --build
# abrir http://localhost:8000/docs
```

## Comandos útiles
```bash
make run        # levanta todo
make migrate    # aplica migraciones
make revision   # crea una nueva revisión (autogenerate)
make down       # apaga y borra volúmenes
make test       # corre tests (contra SQLite de prueba)
```
