# Agro Papa Analytics 🌱📊

Proyecto de análisis y predicción de producción de papa en Argentina,
orientado a apoyar la toma de decisiones en productores agrícolas.

## 🎯 Objetivo
Brindar insights accionables sobre:
- evolución de la producción
- eficiencia productiva (tn/ha)
- detección de años anómalos
- proyección de escenarios futuros

## 🧠 Enfoque
- Datos oficiales FAOSTAT (FAO)
- Pipeline ETL automático
- Base de datos SQL
- Análisis explicable (no caja negra)
- Visualización interactiva

## 🏗️ Arquitectura

- Ingesta: descarga bulk FAOSTAT
- Transformación: filtrado Argentina + Papa
- Persistencia: SQLite + SQLAlchemy
- Analítica: Python (pandas, sklearn)
- Visualización: Streamlit

## ▶️ Ejecución

```bash
python run_pipeline.py
streamlit run src/dashboard/app.py
