---
name: 03_calendar_generator
description: Multiplica los 6 dolores más frecuentes del ICP en un banco de 30 ángulos y piezas de contenido independientes (1 mes de contenido) aplicando 5 giros estratégicos anclados a citas textuales reales.
---

# Skill 03: Calendar Generator (Multiplicador de Ángulos & Banco de 30 Piezas)

## 🎯 Idea Clave y Propósito
**Un dolor o tema no es un post, es una fuente inagotable que genera múltiples posts.** 
Cada dolor detectado en el avatar puede observarse desde distintas perspectivas o ángulos, y cada ángulo se convierte en una pieza de contenido independiente sobre el mismo tema de fondo.

En lugar de quemar una idea en una sola publicación, esta skill toma la investigación de mercado y multiplica sistemáticamente la materia prima sin inventar temas artificiales.

---

## 🚫 Qué NO es este ejercicio
Es fundamental tener claridad sobre los límites operativos de esta etapa:
- ❌ **NO se están escribiendo los posts finales**: La redacción del micro-copy de cada slide y el caption corresponden a `05_copywriter`.
- ❌ **NO se está diseñando el carrusel**: La estructura narrativa, selección de arquetipos y storyboard corresponden a `04_carousel_architect`.
- ❌ **NO es un planificador/scheduler de publicación**: No calendariza horas ni fechas en redes sociales.
- ✅ **El objetivo único**: Generar, estructurar y priorizar un **banco de materia prima de 30 ángulos de alto impacto**, anclados a la voz auténtica del cliente para evitar caer en contenido genérico ("AI slop").

---

## 🔄 Los Cinco Ángulos (Giros) para Multiplicar cada Tema
Ganchos y giros de contenido probados en batalla por creadores de alto rendimiento para abordar un mismo dolor:

1. **Explicar el Mecanismo**: Describe *por qué* ocurre ese dolor; expone la causa de fondo y el principio técnico/estructural detrás del problema del cliente.
2. **Quitarle la Culpa al Usuario**: Reformula el problema para que la persona no se sienta responsable ni culpable de su situación (por ejemplo: no es que "le falte fuerza de voluntad" o "coma de más", sino que hay un factor externo, hormonal o de diseño de entorno detrás).
3. **Contar un Caso**: Muestra la historia, el testimonio o el ejemplo específico de alguien real que vivió exactamente ese dolor y logró resolverlo.
4. **Hacer una Comparación**: Contrasta lo que la gran mayoría hace (y fracasa) contra lo que realmente funciona (*Esto vs Aquello*), o compara métodos, hábitos y herramientas opuestas.
5. **Responder una Objeción**: Aborda y neutraliza directamente la duda, objeción o miedo no expresado en voz alta que le impide al cliente dar el paso o adoptar la solución.

> [!IMPORTANT]
> **Regla de Aislamiento de Ángulos**: Cada ángulo corresponde a una **pieza de contenido independiente**. 
> Meter varios ángulos en un mismo post hace que el mensaje pierda fuerza y claridad porque intenta decir demasiadas cosas a la vez. Un post = Un ángulo = Una sola idea central contundente.

---

## 🧮 La Multiplicación: De Dolores Individuales a un Banco de 30 Piezas
El núcleo matemático de este sistema es simple pero implacable:
$$\mathbf{6\text{ dolores más frecuentes}} \times \mathbf{5\text{ giros estratégicos}} = \mathbf{30\text{ piezas de contenido distintas}}$$

- Equivale a **1 mes completo de publicaciones diarias**.
- Cero bloqueo creativo o "pantalla en blanco".
- Se nutre estrictamente de los **6 dolores más frecuentes** identificados en la **Tabla N° 1 de la Voz del Cliente (VoC)** proveniente de `01_content_researcher`.

---

## 📥 Entradas Requeridas
1. **Top 6 Dolores del ICP**: Extraídos de la Tabla 1 de VoC (`01_content_researcher`), ordenados por frecuencia de menciones y acompañados de sus citas textuales (*verbatims*).
2. **Contexto de Marca e ICP** (`00_brand_icp_core`): Tono, vocabulario prohibido y promesa de valor.
3. **Directrices Estratégicas** (`02_content_strategist`): Pilares temáticos y nivel de sofisticación del avatar.

---

## 📤 Salidas Producidas: La Tabla de 4 Columnas
La entrega oficial es una tabla exhaustiva estructurada con 4 columnas obligatorias:

| Dolor (VoC) | Giro Aplicado | Titular Resultante (Gancho / Hook) | Cita Textual del Cliente (Ancla Real) |
| :--- | :--- | :--- | :--- |
| **Dolor 1**: [Nombre del dolor] | 1. Mecanismo | [Titular Scroll-Stopper centrado en la causa] | *"[Frase literal del cliente que valida el dolor]"* |
| **Dolor 1**: [Nombre del dolor] | 2. Quitar culpa | [Titular reformulando la responsabilidad] | *"[Frase literal del cliente que valida el dolor]"* |
| **Dolor 1**: [Nombre del dolor] | 3. Caso | [Titular con historia o ejemplo de éxito] | *"[Frase literal del cliente que valida el dolor]"* |
| **Dolor 1**: [Nombre del dolor] | 4. Comparación | [Titular de contraste: Método erróneo vs correcto] | *"[Frase literal del cliente que valida el dolor]"* |
| **Dolor 1**: [Nombre del dolor] | 5. Objeción | [Titular derribando la resistencia oculta] | *"[Frase literal del cliente que valida el dolor]"* |
| ... *(repitiendo para los 6 dolores hasta completar las 30 filas)* | ... | ... | ... |

> [!TIP]
> **Blindaje contra el "AI Slop"**: Anclar cada uno de los 30 ángulos a una **cita textual real** es lo que preserva el lenguaje auténtico del cliente, garantizando que el titular no suene genérico, artificial o cliché.

---

## 💾 Almacenamiento y Persistencia (Storage in .md)
El output generado por `calendar_generator` **deberá almacenarse obligatoriamente en la carpeta `storage/` en formato Markdown (`.md`)**.

- **Ubicación en corrida del pipeline**: `storage/runs/<run_id>/calendar_angles_matrix.md`
- **Ubicación centralizada directa**: `storage/calendar_angles_matrix.md`
- **Formato requerido**: Archivo `.md` (Markdown) con:
  1. Metadatos de la corrida (tema analizado, fecha, fórmula: 6 dolores × 5 giros = 30 piezas).
  2. La tabla de 4 columnas obligatorias con las 30 filas completas.
  3. Desglose del ángulo seleccionado para el carrusel en curso.
  4. Fórmulas de hooks virales complementarias.

---

## 🤖 El Prompt Operativo y su Lógica
Para ejecutar esta skill de manera automatizada o asistida, utiliza la siguiente secuencia lógica:

```text
PROMPT DE EJECUCIÓN (Skill 03 - Calendar Generator):
Actúa como un estratega senior de contenido y viralidad.
1. Toma los 6 dolores más frecuentes identificados en la Tabla Número Uno de la Voz del Cliente (VoC) generada por '01_content_researcher'.
2. Aplica a cada uno de esos 6 dolores los 5 giros de contenido probados:
   - Giro 1: Explicar el mecanismo (causa profunda).
   - Giro 2: Quitarle la culpa al usuario (desculpabilización / factor externo).
   - Giro 3: Contar un caso (historia o ejemplo de resolución).
   - Giro 4: Hacer una comparación (lo que la mayoría hace vs lo que funciona).
   - Giro 5: Responder una objeción (miedo o duda no dicha).
3. Asegura que cada ángulo funcione como un post 100% independiente (no mezclar giros en un mismo titular).
4. Organiza el resultado final en una tabla estructurada de 30 filas con exactamente 4 columnas:
   - Columna 1: Dolor
   - Columna 2: Giro Aplicado
   - Columna 3: Titular Resultante (Hook de alto impacto para Slide 01)
   - Columna 4: Cita Textual (la frase exacta del cliente de donde surge el ángulo).
```

---

## 📂 Archivos y Plantillas Asociadas
- [calendar_angles_matrix.md](file:///e:/FILES%202026/MVP_VIBECODE+AGENTIC/Content%20agentic%20system/skills/03_calendar_generator/templates/calendar_angles_matrix.md): Plantilla oficial de la matriz de 30 ángulos con la tabla de 4 columnas.
- [viral_hooks_catalog.md](file:///e:/FILES%202026/MVP_VIBECODE+AGENTIC/Content%20agentic%20system/skills/03_calendar_generator/templates/viral_hooks_catalog.md): Catálogo de fórmulas de titulares virales para complementar la redacción de los ganchos.
