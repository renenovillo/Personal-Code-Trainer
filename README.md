# Personal Code Trainer

Práctica deliberada de **SQL**, **Python** y **TypeScript**, directo en el navegador — sin instalar nada, sin backend, sin costo. ~50 ejercicios por lenguaje, organizados por tema y nivel de dificultad, más la **Ruta FDE**: un plan de 24 semanas para llegar a Forward Deployed Engineer de IA, con 224 ejercicios y un entregable por semana, y la **Ruta Datos**: ciencia de datos desde qué es un dato hasta defender un análisis, con 124 ejercicios.

🔗 **En vivo:** https://pct.si593.com (también responde en https://renenovillo.github.io/Personal-Code-Trainer/)

## Qué incluye

- **Compilador en el navegador** — Python vía [Pyodide](https://pyodide.org/) (WebAssembly) y SQL vía [sql.js](https://sql.js.org/) (SQLite compilado a WASM). Todo corre en tu máquina; ningún código se envía a un servidor.
- **~50 ejercicios por lenguaje**, agrupados por tema (no solo por dificultad): filtrado, agregaciones, JOINs, subconsultas, DML, y en el nivel avanzado — modelado de datos, integridad referencial, CTEs, window functions, complejidad algorítmica, generadores, recursión.
- **Botones separados "Ejecutar" y "Validar"** — explora y depura libremente sin que cada intento cuente como error; valida solo cuando estés listo (patrón Run/Submit de LeetCode).
- **Pistas en 3 fases + solución**, sin costo de XP — para que pedir ayuda nunca se sienta como perder.
- **Explorador de contexto automático** — muestra el esquema de tablas (SQL) o las variables disponibles (Python) sin que tengas que memorizarlas.
- **Gamificación**: XP, racha diaria, niveles, insignias y un dashboard con historial de 14 días.
- **Contenido modular y extensible** — el esquema JSON que define lenguajes/ejercicios está documentado en `SCHEMA_SPEC` (`src/App.jsx`), pensado para que cualquier IA genere o amplíe contenido nuevo sin tocar el resto del código.
- **Progreso guardado en la nube (opcional)** — con una cuenta (correo y contraseña) el progreso se sincroniza solo entre dispositivos y sobrevive a que el navegador borre sus datos. Sin cuenta, sigue funcionando en el navegador (localStorage) como siempre.

## Ruta FDE · Forward Deployed Engineer de IA

Menú **Ruta FDE** (enlace directo: `#/fde`, o `#/fde/semana-5` para una semana). Una semana 0 de preparación y 24 semanas en 5 tramos: Python de producción y Bash → nano ruta de C (procedural vs objetos) → TypeScript y Next.js → SQL multidialecto, RAG y despliegue → proyecto integrador con lectura de Java y C#.

Pensada para alguien que sabe Python de datos y SQL, y nada más: **76 lecciones** que parten de primeros principios (qué es un proceso, HTTP como texto, memoria y punteros, el event loop, UI = f(estado), JWT...). Cada lección trae conceptos, un **puente desde Python** (tabla de equivalencias), un **ejemplo resuelto** comentado y práctica graduada. Cada semana cierra con un **escenario real**: un ticket de alguien de ElectroAustro, el cliente ficticio de toda la ruta (una cadena de electrodomésticos con un ERP heredado), con datos sucios y criterios de aceptación.

- **Sin fechas fijas:** avanzas a tu ritmo. La semana en curso es la primera cuyo entregable no has registrado, y las revisiones se marcan al terminar las semanas 4, 8, 12, 16, 20 y 24.
- **Un entregable por semana** (+100 XP): se marca pegando el enlace de GitHub, porque la regla de oro es que el entregable corra y viva en GitHub.
- **224 ejercicios ejecutables y de lectura**: Python y SQL con los runners de siempre; **TypeScript** (sucrase + Web Worker), **Bash** (just-bash: shell simulado con archivos en memoria, pipes, awk, scripts) y **YAML** (muestra la estructura que produce y valida contra ella). C, Java y C# se practican leyendo código y simulando su modelo en Python (la memoria como arreglo, una vtable a mano, un malloc de juguete).
- **6 revisiones** (cada 4 semanas) con las tres preguntas del plan, e insignias propias de la ruta.

### Editar el contenido de la ruta

El contenido se escribe en Python legible en `content/fde/`: `route.py` (fases, semanas, entregables, el cliente), `fund0.py` … `fund4.py` y `fund_c.py` (lecciones de fundamentos y escenarios) y `phase1.py` … `phase4.py` e `interlude.py` (ejercicios base que las lecciones ubican con `take()`). En los ejercicios nuevos la solución se escribe una sola vez y `⟦…⟧` marca lo que el estudiante completa; el starter se deriva solo. Todo se compila a `src/fde/content.json`:

```bash
npm run fde:build     # content/fde/*.py → src/fde/content.json
npm run verify:fde    # corre cada solución con Pyodide 0.23.4, sql.js 1.8.0 y el runner TS
```

`verify:fde` comprueba que cada solución corre y produce salida, que es determinista y que el starter sin resolver **no** pasa la validación. El workflow de despliegue lo ejecuta antes del build: si un ejercicio queda roto, no se publica.

## Ruta Datos · Ciencia de datos: Integridad Cívica

Pestaña **Ruta Datos** (enlace directo: `#/datos`, o `#/datos/modulo-3`). Reconstruye el trabajo técnico que muestra la película *The Social Reckoning*, empezando por qué es un dato.

- **13 módulos, 42 lecciones y 124 ejercicios** en 5 tramos: cimientos (medir, resumir, azar, muestra, NumPy y pandas) → clasificadores y umbrales → tasas por grupo → ranking y causalidad → proyecto integrador.
- **A mano antes que con librería:** la desviación estándar, la binomial, Bayes, TF-IDF, la regresión logística, kappa y Wilson se programan desde cero.
- **Casos reales** de documentos internos de Facebook, con su fuente, y un ticket por módulo de **Plaza**, una red social ficticia. Los datos de los ejercicios son simulados.
- **Prueba de salida** por módulo (+50 XP): respondes con tus palabras, comparas con una respuesta modelo y la registras. El módulo en curso es el primero sin registrar.

El contenido vive en `content/ds/` y usa los mismos constructores que la Ruta FDE:

```bash
npm run ds:build      # content/ds/*.py → src/ds/content.json
npm run verify:ds     # corre cada solución con Pyodide, NumPy, pandas y scikit-learn (la primera vez los descarga)
```

En los quizzes de ambas rutas la app baraja el orden de las opciones al mostrarlas (siempre el mismo para cada pregunta).

## Guardado en la nube (Supabase)

Botón **☁ Guardar** en el encabezado. Cada avance se sube a la nube automáticamente (agrupando cambios seguidos) y, al volver a la pestaña, se trae lo que hayas hecho en otro dispositivo.

- **Por qué hace falta:** el progreso vivía solo en el navegador, así que se perdía al borrar los datos del sitio (opción de limpiar al cerrar, extensiones, incógnito, Safari tras 7 días sin visitas) o al cambiar de computadora.
- **Fusión sin pérdidas** (`src/cloud/merge.js`): la primera vez que un dispositivo se vincula a la cuenta se hace una unión (ningún ejercicio, insignia ni entregable se pierde). Después gana la copia modificada más recientemente, para que desmarcar algo en otro dispositivo no lo resucite.
- **Seguridad:** la URL y la clave `anon` de `src/cloud/config.json` son públicas por diseño; cada usuario solo puede leer y escribir su propia fila gracias a Row Level Security (`supabase/schema.sql`).
- **Sin conexión o nube pausada:** el progreso sigue guardándose en el dispositivo, el botón muestra ☁ ⚠ y se sube al reconectar.
- Si `config.json` está vacío, el botón no aparece y la app funciona como antes.

### Que Supabase no pause el proyecto

El plan gratuito pausa los proyectos con poca actividad de base de datos en 7 días. `.github/workflows/keepalive.yml` corre 3 veces al día (cada 3 días no alcanzó: el proyecto se pausó el 12 de diciembre de 2026) y llama a `public.ping()`, que **escribe** en la tabla `heartbeat` (una consulta real, no solo una conexión). Como GitHub desactiva los workflows programados de repos públicos sin actividad en 60 días, el mismo workflow se re-habilita por API en cada corrida. Se puede correr a mano desde la pestaña Actions (*Latido de Supabase → Run workflow*).

### Configurar el proyecto

1. Crea un proyecto gratuito en [supabase.com](https://supabase.com).
2. SQL Editor → pega `supabase/schema.sql` → Run.
3. Authentication → Sign In / Providers → Email: **Confirm email activado** (decisión del proyecto: evita cuentas falsas; sin confirmar no hay sesión ni progreso). El enlace del correo vuelve a la misma URL de la app (`emailRedirectTo`), así que en Authentication → URL Configuration la *Site URL* debe ser la de producción y las *Redirect URLs* deben incluir `https://pct.si593.com/**` y `https://renenovillo.github.io/Personal-Code-Trainer/**`.
   - Sin SMTP propio, Supabase solo envía correos a miembros del equipo de la organización y con un límite muy bajo por hora: suficiente para uso personal. Para abrir PCT a otras personas hay que configurar un SMTP propio (por ejemplo con el dominio si593.com).
   - Opcional: `supabase/limpieza.sql` programa con pg_cron una limpieza diaria de cuentas con más de 3 días sin confirmar y sin progreso.
4. Project Settings → API: copia la *Project URL* y la clave publicable (`sb_publishable_…`) a `src/cloud/config.json` y haz push.

## Stack técnico

- [React 18](https://react.dev/) + [Vite 5](https://vitejs.dev/)
- [Pyodide 0.23.4](https://pyodide.org/) (runner de Python; se carga desde jsDelivr, con NumPy, pandas y scikit-learn bajo demanda, y cdnjs de respaldo)
- [sql.js 1.8.0](https://sql.js.org/) (runner de SQL, SQLite sobre WebAssembly)
- [sucrase](https://github.com/alangpierce/sucrase) + Web Worker (runner de TypeScript: quita los tipos y ejecuta aislado, con límite de 4 s; no hace chequeo de tipos, igual que `tsx`)
- [Supabase](https://supabase.com) (Auth + Postgres con RLS) para el guardado en la nube, cargado bajo demanda
- Despliegue automático a **GitHub Pages** vía GitHub Actions, con dominio propio `pct.si593.com` (DNS en Cloudflare)

## Desarrollo local

Requiere [Node.js](https://nodejs.org/) 18+.

```bash
npm install
npm run dev       # http://localhost:5173
```

```bash
npm run build     # genera dist/ listo para producción
npm run preview   # sirve dist/ localmente para probarlo
```

## Despliegue

Cada `push` a `main` dispara el workflow `.github/workflows/deploy.yml`, que verifica la Ruta FDE y la Ruta Datos, compila la app y la publica en GitHub Pages automáticamente.

`vite.config.js` usa `base: './'` (rutas relativas), así el mismo build funciona en el dominio propio y en la URL de GitHub Pages, y renombrar el repositorio ya no rompe los assets.

**Dominio propio:** registro `CNAME pct → renenovillo.github.io` en Cloudflare DNS (solo DNS, nube gris) y `pct.si593.com` como *Custom domain* en Settings → Pages, con *Enforce HTTPS*.

## Agregar o ampliar contenido

Todo el contenido vive en el objeto `CONTENT.languages` dentro de `src/App.jsx`. El esquema está documentado en la constante `SCHEMA_SPEC` de ese mismo archivo, pensada para que cualquier IA —o tú mismo— pueda generar nuevos ejercicios, lecciones o incluso lenguajes completos con solo seguir esa estructura. No se requiere tocar la lógica de la UI, el compilador, el sistema de XP ni el dashboard: todo se adapta automáticamente al contenido declarado.

## Licencia

Proyecto personal de aprendizaje. Sin licencia formal por ahora.
