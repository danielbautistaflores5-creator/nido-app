# NIDŌ — Tu espacio, tu ritmo
Prototipo funcional local, en español. No es un producto clínico.

## Windows
1. Extrae el ZIP. Instala Python 3.10 o superior si no lo tienes.
2. Abre una terminal en esta carpeta.
3. `py -m pip install -r requirements.txt`
4. `py -m uvicorn app.main:app --host 127.0.0.1 --port 8000`
5. Abre http://127.0.0.1:8000 en Chrome o Edge. También puedes usar iniciar.bat.

## Referencia
No se recibió GIF ni archivo de plantilla Figma. El diseño provisional usa los colores del contrato. Coloca el GIF original sin modificar en frontend/assets/reference.gif. Se mostrará en bienvenida excepto en modo bajo estímulo o movimiento reducido.

## Alcance y desviaciones
MVP local monousuario. SQLite con registros JSON mediante SQLAlchemy y API FastAPI; no se implementaron todos los modelos relacionales ni rutas específicas del contrato. Las tareas tienen edición, estados, proyecto, fecha y duración; faltan recurrencia, etiquetas, subtareas estructuradas y desarchivado. Kanban mediante botones; agenda es lista de fechas, no calendario semanal. Módulos básicos para las nueve dimensiones, sin análisis sensorial, diario de intensidad estructurado ni edición de registros genéricos. Asistente heurístico. Cuestionario guarda borrador en sesión y preferencias confirmadas, no respuestas históricas. Conversión usa ID determinista pero no transacción única. PWA cachea interfaz, no operaciones offline ni IndexedDB. No hay control de versiones, autenticación ni cifrado de base. No publicar en internet. Los diarios son accesibles a quien tenga acceso al equipo. Exportación y borrado abarcan registros de la base, no copias externas. El dictado depende del navegador. No hay certificación WCAG ni auditoría de seguridad. No se verificó instalación en teléfonos.

## Pruebas
`py -m pytest -q` comprueba lógica de adaptación y asignación. No sustituye pruebas de navegador, accesibilidad, sincronización o seguridad.
