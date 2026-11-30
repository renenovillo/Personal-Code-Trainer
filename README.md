# Personal Code Trainer

Práctica deliberada de **SQL**, **Python** y **TypeScript**, directo en el navegador — sin instalar nada, sin backend, sin costo. ~50 ejercicios por lenguaje, organizados por tema y nivel de dificultad, más la **Ruta FDE**: un plan de 24 semanas para llegar a Forward Deployed Engineer de IA, con 100 ejercicios y un entregable por semana.

🔗 **En vivo:** https://pct.si593.com (también responde en https://renenovillo.github.io/Personal-Code-Trainer/)

## Qué incluye

- **Compilador en el navegador** — Python vía [Pyodide](https://pyodide.org/) (WebAssembly) y SQL vía [sql.js](https://sql.js.org/) (SQLite compilado a WASM). Todo corre en tu máquina; ningún código se envía a un servidor.
- **~50 ejercicios por lenguaje**, agrupados por tema (no solo por dificultad): filtrado, agregaciones, JOINs, subconsultas, DML, y en el nivel avanzado — modelado de datos, integridad referencial, CTEs, window functions, complejidad algorítmica, generadores, recursión.
- **Botones separados "Ejecutar" y "Validar"** — explora y depura libremente sin que cada intento cuente como error; valida solo cuando estés listo (patrón Run/Submit de LeetCode).
- **Pistas en 3 fases + solución**, sin costo de XP — para que pedir ayuda nunca se sienta como perder.
- **Explorador de contexto automático** — muestra el esquema de tablas (SQL) o las variables disponibles (Python) sin que tengas que memorizarlas.
- **Gamificación**: XP, racha diaria, niveles, insignias y un dashboard con historial de 14 días.
- **Contenido modular y extensible** — el esquema JSON que define lenguajes/ejercicios está documentado dentro de la propia app (menú `⋯` → "Esquema de contenido"), pensado para que cualquier IA genere o amplíe contenido nuevo sin tocar el resto del código.
- **Progreso persistente en tu navegador** (localStorage) — nadie más ve tus datos; no hay cuenta ni servidor.

## Ruta FDE · Forward Deployed Engineer de IA

Menú **Ruta FDE** (enlace directo: `#/fde`, o `#/fde/semana-5` para una semana). 24 semanas en 5 tramos: Python de producción y Bash → nano ruta de C (procedural vs objetos) → TypeScript y Next.js → SQL multidialecto, RAG y despliegue → proyecto integrador con lectura de Java y C#.

- **Calendario real** desde el lunes 7 de diciembre de 2026, con la semana actual resaltada. Si se pierde una semana, el botón *Correr 1 semana* mueve todo el calendario (no se comprime).
- **Un entregable por semana** (+100 XP): se marca pegando el enlace de GitHub, porque la regla de oro es que el entregable corra y viva en GitHub.
- **Práctica por semana**: teoría en 5 bullets y ejercicios ejecutables — Python y SQL con los runners de siempre, TypeScript con un runner nuevo — más preguntas de lectura de código para Bash, C, YAML, HCL, Java y C#.
- **6 revisiones** (cada 4 semanas) con las tres preguntas del plan, e insignias propias de la ruta.

### Editar el contenido de la ruta

El contenido se escribe en Python legible en `content/fde/` (`route.py` para fases, semanas y entregables; `phase1.py` … `phase4.py` e `interlude.py` para las lecciones) y se compila a `src/fde/content.json`:

```bash
npm run fde:build     # content/fde/*.py → src/fde/content.json
npm run verify:fde    # corre cada solución con Pyodide 0.23.4, sql.js 1.8.0 y el runner TS
```

`verify:fde` comprueba que cada solución corre y produce salida, que es determinista y que el starter sin resolver **no** pasa la validación. El workflow de despliegue lo ejecuta antes del build: si un ejercicio queda roto, no se publica.

## Stack técnico

- [React 18](https://react.dev/) + [Vite 5](https://vitejs.dev/)
- [Pyodide 0.23.4](https://pyodide.org/) (runner de Python)
- [sql.js 1.8.0](https://sql.js.org/) (runner de SQL, SQLite sobre WebAssembly)
- [sucrase](https://github.com/alangpierce/sucrase) + Web Worker (runner de TypeScript: quita los tipos y ejecuta aislado, con límite de 4 s; no hace chequeo de tipos, igual que `tsx`)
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

Cada `push` a `main` dispara el workflow `.github/workflows/deploy.yml`, que verifica la Ruta FDE, compila la app y la publica en GitHub Pages automáticamente.

`vite.config.js` usa `base: './'` (rutas relativas), así el mismo build funciona en el dominio propio y en la URL de GitHub Pages, y renombrar el repositorio ya no rompe los assets.

**Dominio propio:** registro `CNAME pct → renenovillo.github.io` en Cloudflare DNS (solo DNS, nube gris) y `pct.si593.com` como *Custom domain* en Settings → Pages, con *Enforce HTTPS*.

## Agregar o ampliar contenido

Todo el contenido vive en el objeto `CONTENT.languages` dentro de `src/App.jsx`. La app trae su propia documentación del esquema (pestaña **Esquema de contenido**, en el menú `⋯`), pensada para que cualquier IA —o tú mismo— pueda generar nuevos ejercicios, lecciones o incluso lenguajes completos con solo seguir esa estructura. No se requiere tocar la lógica de la UI, el compilador, el sistema de XP ni el dashboard: todo se adapta automáticamente al contenido declarado.

## Licencia

Proyecto personal de aprendizaje. Sin licencia formal por ahora.
