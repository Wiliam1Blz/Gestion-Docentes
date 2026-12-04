# Gestión Docente 2.0 — plan de evolución

La actualización conserva la aplicación existente y establece una ruta por etapas. Tecnologías: HTML, CSS, JavaScript, Python y MySQL. Node.js es el entorno que ejecuta el backend JavaScript actual.

## Incluido en esta actualización

- Se conserva el servidor, frontend, módulos funcionales y esquema MySQL existentes.
- Se deja preparado un servicio Python independiente para resúmenes descriptivos de evaluaciones y asistencia, sin conexión directa a la base ni decisiones sobre personas.
- Se agregan pruebas automatizadas básicas para autenticación y análisis Python.
- Se agrega guía de seguridad, respaldo y convenciones para migraciones MySQL.
- Se evita imprimir la clave demo en la consola y se exige `CLAVE_DEMO` en producción.
- Se refuerza la validación de rutas de archivos estáticos.

## Etapas siguientes

1. **Diagnóstico y protección:** inventario de módulos, respaldo probado, pruebas de regresión y datos de desarrollo separados.
2. **Backend JavaScript:** separar progresivamente rutas, validaciones y lógica de negocio sin cambiar contratos que use el frontend.
3. **Seguridad:** sesiones revocables, recuperación de contraseña, segundo factor y límites de acceso compartidos entre instancias.
4. **Módulos institucionales:** documentos, calendario, notificaciones e historial de compromisos, con permisos por rol.
5. **Python:** ampliar análisis agregado, tendencias y recomendaciones de capacitación con revisión humana y trazabilidad.
6. **Interfaz:** búsqueda global, filtros, gráficos, accesibilidad y mejoras responsive respetando la interfaz existente.
7. **Calidad y despliegue:** pruebas de integración, carga y seguridad, backups automáticos, monitoreo y guía de recuperación.

## Principios para no perder funciones

- No borrar ni renombrar módulos existentes durante la modernización inicial.
- Cada cambio de base debe ser aditivo y contar con respaldo.
- Validar login, docentes, evaluaciones, capacitaciones, cupos, constancias y exportaciones después de cada etapa.
- No reemplazar datos reales con datos de demostración.
