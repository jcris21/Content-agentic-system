---
name: planear-mi-semana
description: Gira dolores en ángulos, cura 7 ideas y arma el calendario semanal. Usar siempre que pida planear mi semana de contenido, ideas de posts para la semana o armar calendario.
---

# Skill: Planear Mi Semana (Procedimiento de Curaduría & Calendario Semanal)

## 📌 Naturaleza y Propósito del Skill
Este skill **NO guarda información del negocio, identidad de marca ni avatares de cliente** (esa información reside exclusivamente en `brand_icp_core` y `content_researcher`). 

Este skill contiene estricta y exclusivamente el **PROCEDIMIENTO OPERATIVO** en 4 pasos para transformar dolores reales en un calendario semanal de 7 días con máxima tensión, tracción y validación.

---

## 🚫 Reglas Inquebrantables del Sistema
1. **Toda cita textual va sin corregir y con su fuente**: Se preserva la ortografía, modismos y palabras exactas del cliente (*verbatim puro*).
2. **Nada inventado**: Ni citas, ni marcas, ni métricas, ni casos de éxito artificiales.
3. **Titulares en las palabras de mi cliente, no en lenguaje de marca**: Cero jerga corporativa, palabras técnicas complejas o tecnicismos de marketing.
4. **Muchos ángulos, pocos posts**: El banco de ángulos es intencionalmente amplio; la semana requiere únicamente **7 piezas de élite**.

---

## 📋 El Proceso en 4 Pasos

### PASO 0 — Verificación de Fuentes y Dependencias
Antes de generar una sola idea o línea de copy, realiza esta inspección obligatoria:

1. **Búsqueda de dependencias primarias**:
   - Localiza el skill `brand_icp_core` (archivos de marca, tono e ICP) y `content_researcher` (documentos de minería de Voz del Cliente - VoC, dolores y verbatims).
   - > [!WARNING]
     > **Condición de Parada Inmediata**: Si `brand_icp_core` o `content_researcher` **NO están disponibles**, **DETENTE INMEDIATAMENTE Y DÍSELO AL USUARIO**. No asumas el perfil de cliente ni inventes dolores.
2. **Búsqueda de material complementario e histórico en el proyecto**:
   - **Input Obligatorio de Última Ejecución (Anti-Repetición)**: Localiza e inspecciona obligatoriamente el **archivo `.md` del último folder creado en `storage/runs/`** (ordenado cronológicamente por timestamp, ej. `storage/runs/run_20260930_004900_creanovas/calendar_angles_matrix.md` o `CAROUSEL_COMPLETE_PREVIEW.md` / `03_ideas_output.json`):
     - **Objetivo**: Extraer los ángulos, titulares, dolores VoC, giros y ganchos abordados en la corrida más reciente para marcarlos en el historial activo y **evitar estrictamente repetir los mismos temas o quemar ganchos recientes**.
   - **Banco de ángulos centralizado**: Revisa si existe un banco previo general (ej. `storage/calendar_angles_matrix.md` o plantillas de `03_calendar_generator`).
   - **Documento de ideas fuera de nicho**: Busca estructuras, ganchos o formatos prestados de otras industrias/categorías para enriquecer la narrativa.

---

### PASO 1 — GIRAR (Multiplicación de Dolores en 5 Ángulos)
Toma los dolores más frecuentes identificados en la Voz del Cliente (VoC) y aplica rigurosamente a cada uno los **5 giros estratégicos**:

1. **Explicar el Mecanismo**: Revela la causa estructural y por qué ocurre ese problema a nivel técnico o sistémico.
2. **Quitarle la Culpa**: Reformula el problema hacia factores externos, herramientas erróneas o métodos obsoletos, liberando al usuario de la culpa personal.
3. **El Caso**: Narra la historia, ejemplo o testimonio concreto de alguien real que enfrentó exactamente esa fricción y la superó.
4. **La Comparación**: Contrasta la vía tradicional/ineficaz vs. el enfoque moderno que sí funciona (*Esto vs. Aquello*).
5. **Responder la Objeción**: Desarma de frente la duda, miedo o resistencia silenciosa que frena al cliente.

> [!IMPORTANT]
> **Trazabilidad y Respaldo Obligatorio**:
> Cada ángulo generado debe estar anclado a una cita textual real. 
> **Si un giro no tiene sustento directo en la investigación o vivencia del negocio, márcalo explícitamente como `"sin material"`**. Nunca rellenes con suposiciones.

---

### PASO 2 — CURAR (Selección Quirúrgica de 7 Ángulos)
Filtra el banco de ángulos generados para seleccionar exactamente **7 piezas**, aplicando estos 3 criterios en estricto orden jerárquico:

1. **Frecuencia del Dolor**: ¿Cuántas veces apareció este problema en las menciones de los clientes? (Prioridad a dolores recurrentes #1 a #3).
2. **Incomodidad al Decirlo**: ¿Qué tan incómodo, provocador o contraintuitivo es este ángulo? (Prioriza verdades difíciles que la competencia calla y que rompen el feed).
3. **Sustento Real Disponible Hoy**: ¿Tengo hoy mismo una prueba tangible, un dato, un gráfico o una experiencia real para defender y respaldar este post sin inventar nada?

4. **Filtro Anti-Repetición Histórica (Exclusión del último run)**: ¿Este ángulo, titular o gancho ya fue utilizado en el archivo `.md` del último folder de `storage/runs/`? Si ya fue abordado recientemente, **descártalo obligatoriamente** para mantener el feed fresco y rotar dolores/giros.

> [!NOTE]
> **Transparencia en el Descarte**:
> Debes mostrar explícitamente al usuario una sección de **Ángulos Descartados**, indicando exactamente qué ángulo se descartó y por qué motivo (ej. *"Descartado: ya abordado en el último folder de storage/runs"*, *"Descartado: giro de caso sin evidencia real actual"* o *"Descartado: dolor de menor frecuencia"*).

---

### PASO 3 — CALENDARIO (Estructuración Semanal de 7 Días)
Organiza los 7 ángulos seleccionados en la siguiente tabla semanal:

| Día | Ángulo | Giro | Por qué este día |
| :---: | :--- | :--- | :--- |
| **Lunes** | [Titular en palabras del cliente] | [Uno de los 5 giros] | [Razón estratégica de apertura de semana / mentalidad del avatar] |
| **Martes** | [Titular en palabras del cliente] | [Uno de los 5 giros] | [Razón estratégica de continuidad y profundización] |
| **Miércoles** | [Titular en palabras del cliente] | [Uno de los 5 giros] | [Razón estratégica de contraste o prueba de caso] |
| **Jueves** | [Titular en palabras del cliente] | [Uno de los 5 giros] | [Razón estratégica de objeción o desmitificación] |
| **Viernes** | [Titular en palabras del cliente] | [Uno de los 5 giros] | [Razón estratégica de mecanismo o síntesis práctica] |
| **Sábado** | [Titular en palabras del cliente] | [Uno de los 5 giros] | [Razón estratégica de reflexión, caso o framework] |
| **Domingo** | [Titular en palabras del cliente] | [Uno de los 5 giros] | [Razón estratégica de reseteo, inspiración o preparación semanal] |

#### Reglas de Distribución en el Calendario:
- **Variedad de giros**: Reparte equitativamente los giros a lo largo de la semana.
- **Regla de repetición**: **Nunca coloques tres giros iguales seguidos** (ej. evitar Mecanismo el lunes, Mecanismo el martes y Mecanismo el miércoles).
- **Anti-repetición histórica estricta**: Con base en la inspección obligatoria del archivo `.md` del último folder creado en `storage/runs/` (ej. `calendar_angles_matrix.md`), **no repitas ángulos, premisas ni ganchos ya abordados recientemente**. Garantiza que los 7 días seleccionados ofrezcan enfoques no quemados.
