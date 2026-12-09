# PROMPT MAESTRO — NIDŌ

Actúa como un equipo senior de arquitectura Python, desarrollo frontend, UX/UI móvil, accesibilidad, seguridad, QA y diseño centrado en personas neurodivergentes. Construye una aplicación funcional, no una maqueta ni una landing page. El objetivo es que la organización cotidiana se sienta como un hogar personal, sin exigir productividad constante. El nombre NIDŌ es provisional.

Usa Python para la lógica y HTML/CSS/JavaScript para la interfaz PWA. No sustituyas el GIF ni la plantilla original: si no se proporcionaron, declara el bloqueo y deja un punto de integración reversible. No generes una animación parecida haciéndola pasar por la original. Los ajustes de accesibilidad siempre pueden suspender el movimiento.

Usa el JSON adjunto como contrato técnico. No inventes diagnósticos, no supongas que todas las personas de un perfil tienen las mismas necesidades. Diseña para necesidades combinables. Implementa cada apartado y documenta cualquier desviación.

## PROJECT

- **name**: NIDŌ (provisional)
- **tagline**: Tu espacio, tu ritmo
- **locale**: es-MX
- **purpose**: Organización personal neuroadaptativa, no diagnóstico ni tratamiento
- **deliverable**: PWA funcional mobile-first, código fuente completo, ejecutable localmente

## REFERENCE

- **gif_path**: None
- **status**: pendiente de recibir archivo original
- **rules**:
  - Usar el GIF original sin recodificar, recortar, cambiar velocidad, fotogramas, colores ni sustituirlo
  - Conservar composición y animación de la referencia si está disponible
  - Usar imagen estática o fondo neutro al activar bajo estímulo o reduced motion
  - Si falta referencia, usar placeholder explícito sin inventar equivalencia visual

## STACK

- **backend**: Python FastAPI, Pydantic, SQLAlchemy, SQLite
- **frontend**: HTML semántico, CSS modular, JavaScript ES modules
- **pwa**: manifest, service worker, IndexedDB para operaciones offline
- **optional_packaging**: Capacitor con backend HTTPS desplegado por separado
- **tests**: pytest y Playwright

## DESIGN

- **direction**: hogar digital, acogedor, glassmorphism moderado subordinado a referencia
- **tokens**:
  - **background**: #F5F3F8
  - **surface**: #FFFFFF
  - **text**: #29263A
  - **primary**: #514479
  - **sage**: #DCE9DF
  - **focus**: #315E9A
  - **radius_px**: 24
  - **touch_min_px**: 48
  - **font_base_px**: 16
- **rules**:
  - Contraste WCAG 2.2 AA como objetivo verificable, incluso sobre cristal
  - No usar color como único indicador
  - No audio automático, flashes, confeti ni movimiento obligatorio
  - Estados de foco visibles, navegación por teclado, etiquetas accesibles
  - Responsive 320–1440 px, safe areas y zoom al 200%
  - Sin rachas punitivas, rankings, culpa ni urgencia artificial

## ONBOARDING

- **steps**:
  - Bienvenida y privacidad
  - Preferencias funcionales
  - Apariencia y estímulos
  - Vista previa y confirmación
- **optional_profile_labels**:
  - TEA
  - TDAH
  - Dislexia
  - Discalculia
  - Disgrafía
  - Dispraxia
  - Tourette
  - Altas capacidades
  - Alta sensibilidad / TPS
- **questions**:
  - **id**: predict
  - **text**: ¿Te ayuda saber qué viene después o preparar alternativas ante cambios?
  - **dimension**: anticipacion
  - **options**:
    - **label**: No por ahora
    - **score**: 0
    - **label**: A veces
    - **score**: 1
    - **label**: Sí, me ayuda mucho
    - **score**: 2
    - **label**: Prefiero no responder
    - **score**: None
  - **id**: focus
  - **text**: ¿Te cuesta empezar, priorizar o retener ideas mientras haces otra cosa?
  - **dimension**: inicio_y_atencion
  - **options**:
    - **label**: No por ahora
    - **score**: 0
    - **label**: A veces
    - **score**: 1
    - **label**: Sí, me ayuda mucho
    - **score**: 2
    - **label**: Prefiero no responder
    - **score**: None
  - **id**: read
  - **text**: ¿Prefieres más espacio entre textos o escuchar instrucciones?
  - **dimension**: lectura
  - **options**:
    - **label**: No por ahora
    - **score**: 0
    - **label**: A veces
    - **score**: 1
    - **label**: Sí, me ayuda mucho
    - **score**: 2
    - **label**: Prefiero no responder
    - **score**: None
  - **id**: time
  - **text**: ¿Te resulta más fácil entender el tiempo con palabras y ayudas visuales?
  - **dimension**: tiempo
  - **options**:
    - **label**: No por ahora
    - **score**: 0
    - **label**: A veces
    - **score**: 1
    - **label**: Sí, me ayuda mucho
    - **score**: 2
    - **label**: Prefiero no responder
    - **score**: None
  - **id**: input
  - **text**: ¿Prefieres hablar o tocar opciones en lugar de escribir?
  - **dimension**: entrada
  - **options**:
    - **label**: No por ahora
    - **score**: 0
    - **label**: A veces
    - **score**: 1
    - **label**: Sí, me ayuda mucho
    - **score**: 2
    - **label**: Prefiero no responder
    - **score**: None
  - **id**: steps
  - **text**: ¿Te ayudan instrucciones muy concretas y controles grandes?
  - **dimension**: secuencias
  - **options**:
    - **label**: No por ahora
    - **score**: 0
    - **label**: A veces
    - **score**: 1
    - **label**: Sí, me ayuda mucho
    - **score**: 2
    - **label**: Prefiero no responder
    - **score**: None
  - **id**: tics
  - **text**: ¿Quieres un espacio privado para registrar tics?
  - **dimension**: registro_privado
  - **options**:
    - **label**: No por ahora
    - **score**: 0
    - **label**: A veces
    - **score**: 1
    - **label**: Sí, me ayuda mucho
    - **score**: 2
    - **label**: Prefiero no responder
    - **score**: None
  - **id**: ideas
  - **text**: ¿Te gustaría guardar ideas y explorar retos con más profundidad?
  - **dimension**: exploracion
  - **options**:
    - **label**: No por ahora
    - **score**: 0
    - **label**: A veces
    - **score**: 1
    - **label**: Sí, me ayuda mucho
    - **score**: 2
    - **label**: Prefiero no responder
    - **score**: None
  - **id**: sensory
  - **text**: ¿Te incomodan los movimientos, sonidos, luces o pantallas saturadas?
  - **dimension**: sensorial
  - **options**:
    - **label**: No por ahora
    - **score**: 0
    - **label**: A veces
    - **score**: 1
    - **label**: Sí, me ayuda mucho
    - **score**: 2
    - **label**: Prefiero no responder
    - **score**: None
- **rules**:
  - No solicitar diagnóstico ni inferirlo a partir de respuestas
  - Permitir omitir todo y usar perfil general
  - Puntaje 2 propone habilitar herramienta; 1 ofrece acceso opcional; 0 o null no activa automáticamente
  - Registro de tics requiere consentimiento explícito independiente
  - Si estímulos=2 recomendar modo bajo estímulo y mostrar vista previa
  - Preferencias explícitas del usuario prevalecen; reduced motion desactiva animaciones no esenciales
  - Combinar módulos sin exclusividad; ofrecer edición y restablecimiento en cualquier momento
  - No activar micrófono ni notificaciones sin autorización contextual

## MODULES

- **profile**: TEA
- **dimension**: anticipacion
- **features**:
  - Guiones sociales editables: pedir ayuda, rechazar invitación, pedir pausa
  - Plan B con cambio explicado y alternativa elegida
  - Después: siguiente actividad visible
  - Rutinas predecibles y aviso opcional de cambios
- **profile**: TDAH
- **dimension**: inicio_y_atencion
- **features**:
  - Vaciar la mente: captura sin clasificación obligatoria y conversión a tarea en un toque
  - Regla de dos minutos como sugerencia descartable
  - Dividir tareas en pasos y mostrar una siguiente acción
  - Temporizador flexible sin penalizaciones
- **profile**: Dislexia
- **dimension**: lectura
- **features**:
  - Espaciado configurable de letras, palabras y líneas
  - Lectura en voz alta de pasos y mensajes del asistente con pausa y velocidad
  - Tipografía legible, alineación izquierda y lenguaje claro
- **profile**: Discalculia
- **dimension**: tiempo
- **features**:
  - Duración en palabras: falta 1 hora y 20 minutos
  - Distribución de tiempo entre tareas con descansos y margen
  - Representación visual y textual sin depender de números o colores
- **profile**: Disgrafía
- **dimension**: entrada
- **features**:
  - Dictado opcional por voz con revisión antes de guardar
  - Tareas rápidas con plantillas y selección por toque
  - Alternativa de teclado si no hay soporte de voz
- **profile**: Dispraxia
- **dimension**: secuencias
- **features**:
  - Rutinas detalladas para vestirse, cepillarse, desayunar y salir de casa
  - Un paso por pantalla opcional, con repetir, omitir y volver
  - Botones grandes y alternativa a arrastrar
- **profile**: Tourette
- **dimension**: registro_privado
- **features**:
  - Diario voluntario de tics con intensidad opcional y notas
  - Sin juicios, metas de reducción ni puntuaciones de éxito
  - Exportación y borrado individual de entradas
- **profile**: Altas capacidades
- **dimension**: exploracion
- **features**:
  - Banco de ideas con etiquetas y vínculos a proyectos
  - Reto del día opcional con niveles de profundidad
  - Espacio de exploración sin obligación de terminar
- **profile**: Alta sensibilidad / TPS
- **dimension**: sensorial
- **features**:
  - Pausa sensorial configurable: silencio, luz baja, presión suave elegida por el usuario o movimiento
  - Diario sensorial con patrones descriptivos, no causales
  - Modo de bajo estímulo sin movimiento, sonido ni destellos y con colores suaves

## SCREENS

- **id**: bienvenida
- **requirements**: GIF original y acceso a comenzar, continuar sin cuestionario y privacidad
- **id**: cuestionario
- **requirements**: Una pregunta por vista, progreso textual, volver, saltar, guardar borrador y vista previa de adaptación
- **id**: hoy
- **requirements**: Saludo opcional, máximo tres prioridades sugeridas, Ahora y Después, tareas sin fecha, capturas rápidas, pausa
- **id**: tareas
- **requirements**: Crear, editar, completar, deshacer, archivar; fecha opcional, recurrencia, prioridad, etiquetas, subtareas, búsqueda y filtros
- **id**: proyectos
- **requirements**: Listas y tablero kanban; mover con botones además de arrastrar; vistas personalizables
- **id**: agenda
- **requirements**: Día y semana, fecha local, duración estimada, bloques flexibles, conflictos y replanificación
- **id**: herramientas
- **requirements**: Catálogo de módulos habilitados, favoritos, rutinas, ideas, guiones, plan B y gestión del tiempo
- **id**: calma
- **requirements**: Pausa guiada opcional sin audio automático, diario sensorial y salida inmediata
- **id**: asistente
- **requirements**: Ayuda contextual para dividir tareas, sugerir siguiente paso y leer textos; sin diagnóstico ni promesas clínicas
- **id**: ajustes
- **requirements**: Editar cuestionario, activar módulos individualmente, tema, espaciado, voz, movimiento, privacidad, exportar y eliminar datos

## DATA MODEL

- **User**:
  - id UUID
  - locale
  - timezone IANA
  - created_at
- **Preference**:
  - user_id
  - dimension
  - value JSON
  - source manual|questionnaire|default
  - updated_at
- **QuestionnaireAnswer**:
  - user_id
  - question_id
  - score nullable
  - consent_version
- **Task**:
  - id UUID
  - user_id
  - project_id nullable
  - title
  - notes
  - status
  - priority
  - due_at nullable
  - duration_minutes nullable
  - recurrence nullable
  - parent_id nullable
  - position
  - version
  - updated_at
- **Project**:
  - id
  - user_id
  - title
  - description
  - archived
- **Capture**:
  - id
  - user_id
  - text
  - converted_task_id nullable
- **Routine**:
  - id
  - user_id
  - title
  - steps JSON
- **JournalEntry**:
  - id
  - user_id
  - kind tic|sensory
  - intensity nullable
  - notes
  - tags JSON
  - created_at
- **Idea**:
  - id
  - user_id
  - title
  - body
  - tags JSON
- **Script**:
  - id
  - user_id
  - scenario
  - text
- **PlanB**:
  - id
  - user_id
  - task_id nullable
  - change_description
  - alternative
- **FocusSession**:
  - id
  - user_id
  - task_id nullable
  - duration_seconds
  - started_at
- **Outbox**:
  - operation_id UUID
  - entity_id
  - payload
  - version
  - status

## API

- **method**: GET
- **path**: /api/v1/preferences
- **purpose**: Leer ajustes efectivos
- **method**: PUT
- **path**: /api/v1/preferences
- **purpose**: Cambiar ajustes manuales
- **method**: POST
- **path**: /api/v1/onboarding/preview
- **purpose**: Calcular propuestas sin persistir
- **method**: POST
- **path**: /api/v1/onboarding/confirm
- **purpose**: Guardar selección confirmada
- **method**: GET
- **path**: /api/v1/tasks
- **purpose**: Listar con filtros y paginación
- **method**: POST
- **path**: /api/v1/tasks
- **purpose**: Crear tarea idempotente
- **method**: PATCH
- **path**: /api/v1/tasks/{id}
- **purpose**: Editar con control de versión
- **method**: DELETE
- **path**: /api/v1/tasks/{id}
- **purpose**: Eliminar tarea
- **method**: POST
- **path**: /api/v1/captures/{id}/convert
- **purpose**: Convertir captura de forma atómica
- **method**: POST
- **path**: /api/v1/time/allocate
- **purpose**: Distribuir tiempo y devolver excedente
- **method**: POST
- **path**: /api/v1/sync
- **purpose**: Sincronizar operaciones pendientes sin duplicados
- **method**: GET
- **path**: /api/v1/export
- **purpose**: Exportar datos propios
- **method**: DELETE
- **path**: /api/v1/account
- **purpose**: Eliminar datos propios previa confirmación

## ACCEPTANCE

- Cuestionario omitible, combinación de perfiles y edición manual persistente
- Crear, editar, completar y deshacer tarea; persistencia tras recarga
- Conversión de captura sin duplicados
- Cada módulo contiene al menos un flujo funcional completo
- Distribución de tiempo nunca excede disponibilidad y comunica pendientes
- Dictado con fallback y lectura con parada
- Modo bajo estímulo y reduced motion detienen animación; GIF original intacto si se aporta
- Pruebas de contraste, teclado, lector de pantalla, zoom y pantallas pequeñas
- Offline: operaciones se recuperan sin pérdida o se muestran conflictos
- Exportar y borrar datos verificablemente
- Sin botones decorativos sin acción, errores visibles y estados vacíos útiles
- No afirmar certificación, premio, compatibilidad universal ni pruebas no ejecutadas

## NAVIGATION

- **bottom_tabs**:
  - hoy
  - tareas
  - proyectos
  - herramientas
  - ajustes
- **quick_action**: Crear tarea o captura
- **secondary_routes**:
  - agenda
  - calma
  - asistente
- **rule**: Máximo cinco pestañas, etiquetas visibles, conservar navegación y foco al volver

## API RULES

- Implementar CRUD equivalente para proyectos, capturas, rutinas, diarios, ideas, guiones y planes B
- Validar tipos, longitudes, fechas, propiedad de recursos y permisos en servidor
- Errores JSON con código y mensaje comprensible; 409 ante conflicto de versión
- Modo local monousuario por defecto, servidor en localhost; para despliegue multiusuario exigir autenticación segura, sesiones HttpOnly, CSRF y HTTPS antes de publicar

## ALGORITHMS

- **time_allocation**: Restar descansos y margen al tiempo disponible. Usar estimaciones y prioridad elegida; distribuir sin exceder presupuesto; informar tareas no asignadas. No inventar estimaciones sin señalarlas.
- **adaptation**: Combinar propuestas por dimensión; preferencias manuales prevalecen; resolver conflictos con vista previa; nunca diagnosticar.
- **sensory_patterns**: Contar asociaciones entre etiquetas y malestar registrado voluntariamente; mostrar tamaño de muestra y no afirmar causalidad.
- **offline**: Cola IndexedDB con UUID de operación, reintentos y conflicto explícito; no cachear diarios sensibles en service worker; limitar persistencia sensible local y explicar riesgos.
- **voice**: SpeechRecognition cuando esté disponible y autorizado; avisar que algunos navegadores procesan voz externamente; no conservar audio; SpeechSynthesis con detener y velocidad; fallback textual.

## PRIVACY

- Minimización de datos; perfiles diagnósticos opcionales no necesarios
- Diarios privados y voluntarios, sin anuncios ni rastreo
- No enviar datos a IA externa por defecto
- Exportación y eliminación real con alcance explicado
- No registrar texto sensible en logs; sin secretos en código
- Sin consejo médico personalizado, diagnóstico ni promesas terapéuticas

## STRUCTURE

- app/main.py
- app/config.py
- app/db.py
- app/models/
- app/schemas/
- app/routers/
- app/services/adaptation.py
- app/services/time_allocation.py
- app/services/sync.py
- frontend/index.html
- frontend/css/tokens.css
- frontend/css/components.css
- frontend/css/accessibility.css
- frontend/js/core/
- frontend/js/views/
- frontend/js/modules/
- frontend/assets/reference.gif
- frontend/manifest.webmanifest
- frontend/sw\.js
- tests/unit/
- tests/e2e/
- requirements.txt
- README.md
- .env.example

## DELIVERY

- Código completo por archivos, sin pseudocódigo ni TODO en flujos esenciales
- README en español con instalación, ejecución, pruebas, límites y despliegue
- Datos ficticios opcionales separados de datos reales
- Informe de pruebas ejecutadas y pendientes, capturas si se pueden generar
- Priorizar MVP funcional antes de integraciones externas y empaquetado nativo

## ORDEN DE IMPLEMENTACIÓN

1. Crear estructura, esquema de datos, migraciones y servidor local.
2. Implementar sistema visual, navegación y onboarding con motor de reglas y vista previa.
3. Implementar tareas, proyectos, capturas, agenda y persistencia.
4. Incorporar los nueve módulos, accesibilidad y asistente contextual basado en reglas.
5. Incorporar PWA, sincronización y manejo de errores.
6. Ejecutar pruebas; reparar fallos; entregar código, instrucciones y limitaciones reales.

## CRITERIO FINAL

No sacrifiques funcionalidad ni accesibilidad por belleza. Usa microtextos como «¿Qué te ayudaría ahora?», «Puedes retomarlo cuando quieras» y «Vamos por una cosa a la vez» sin infantilizar. Los recordatorios y sugerencias son opcionales. La excelencia visual se demuestra por consistencia, legibilidad, rendimiento y control del usuario, no por una promesa de ganar premios.