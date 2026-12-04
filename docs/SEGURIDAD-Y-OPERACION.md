# Seguridad y operación

## Antes de usar datos reales

1. Copiar `.env.example` como `.env` y completar las credenciales de MySQL.
2. Definir una `CLAVE_DEMO` nueva, larga y única. En `NODE_ENV=production` la aplicación no inicia si falta esa variable.
3. Configurar `SECRETO_SESION` con un valor aleatorio de al menos 32 bytes en el entorno de despliegue; mantenerlo fuera del repositorio.
4. Usar HTTPS en producción y `DB_SSL=true` cuando el proveedor MySQL lo requiera.
5. Crear un usuario MySQL dedicado con permisos mínimos sobre la base de la aplicación; evitar usar `root`.
6. Restringir el acceso al puerto del servicio Python; por defecto escucha solo en `127.0.0.1`.

## Respaldos

Realizar un respaldo consistente antes de cambios y conservar copias cifradas fuera del servidor. Ejemplo con MySQL instalado:

```bash
mysqldump --single-transaction -h localhost -u usuario -p certus_docente > respaldo.sql
```

Para restaurar en una base de prueba:

```bash
mysql -h localhost -u usuario -p certus_docente < respaldo.sql
```

Verificar periódicamente que una copia pueda restaurarse. No guardar respaldos ni `.env` en Git.

## Límites conocidos que requieren una etapa posterior

- Los límites de intentos de inicio de sesión y registro siguen en memoria del proceso; en despliegues con varias instancias se necesita un almacén compartido.
- No se implementa todavía recuperación de contraseña, doble factor ni gestión de sesiones revocables.
- Las reglas de permisos existentes se conservan; antes de producción deben probarse con cuentas de cada rol.
- El análisis Python es descriptivo y opcional. No debe usarse para decisiones automáticas sobre docentes.
