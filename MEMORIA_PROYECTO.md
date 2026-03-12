# MEMORIA DEL PROYECTO: SISTEMA DE GESTIÓN ELECTORAL (PT)

**Fecha de Inicio:** 12 de Marzo de 2026
**Estado Actual:** FASE 1 - PROTOTIPO FUNCIONAL DE INTELIGENCIA ELECTORAL

## 1. Arquitectura del Sistema
- **Frontend Core:** Vite + React + TypeScript (Puerto 5173).
- **UI/UX:** Tailwind CSS + shadcn/ui.
- **Backend:** FastAPI (Python) corriendo en Puerto 8080.
- **Base de Datos:** SQLite (`electoral.db`) con esquema relacional normalizado.
- **ETL:** Pipeline en Python (`etl_pipeline.py`) para ingesta de Excel (Resultados 2017-2018).

## 2. Avance de Fase 1 (Resultados Electorales)
- **Ingesta de Datos:** Procesados exitosamente los archivos Excel de Uruapan, Ziracuaretiro, Taretan, Tingambato y Nuevo Parangaricutiro.
- **Base de Datos:**
  - Tablas: `municipios`, `secciones`, `casillas`, `partidos`, `resultados`.
  - Normalización: Partidos y coaliciones separados dinámicamente.
- **Visualización:**
  - Dashboard interactivo con gráfica agregada del Distrito Federal 09.
  - Filtro por municipio para ver detalle de votación por partido.

## 3. Limitaciones Actuales y Deuda Técnica
- **Candidatos:** No se han extraído los nombres de los candidatos (requiere parsing complejo de PDFs `Planillas...pdf`).
- **Historial:** Al no tener nombres, no se puede rastrear el historial de participación ciudadana aún.
- **Coaliciones:** Se tratan como entidades separadas (ej. "CC_PAN_PMC" vs "PAN"), pendiente lógica de desagregación si se requiere.

## 4. Próximos Pasos (Fase 2)
- Implementar `pdfplumber` para extraer nombres de candidatos de las Planillas.
- Integrar módulo de IA (OpenRouter) para consultas en lenguaje natural.
- Desplegar vista de "Dinámica de Partidos" (histórico).
