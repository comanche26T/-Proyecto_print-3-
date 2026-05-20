# Asistente Inteligente Comercial - KraftPack Perú

Proyecto local en Streamlit basado en KraftPack Perú para demostrar el Sprint 3: Razonamiento y Herramientas, bajo la metodología CRISP-ML + Scrum.

El prototipo funciona como un asistente comercial inteligente para consultas sobre empaques, papel kraft, bolsas para delivery, cajas para alimentos, envases y productos relacionados con packaging sostenible.

## Objetivo del Sprint 3

Implementar un agente capaz de interpretar consultas del cliente, recomendar productos y usar herramientas de apoyo para responder de forma contextualizada.

## Funcionalidades demostradas

- Razonamiento básico para identificar intención comercial.
- Herramientas simuladas de consulta de catálogo, recomendación, cotización y disponibilidad.
- Memoria a corto plazo para conservar producto, necesidad, herramienta usada y últimos mensajes.
- Manejo de errores cuando la solicitud no coincide con el catálogo simulado.
- Interfaz local en Streamlit para visualizar el informe y probar el agente.

## Requisitos de instalación

- Python 3.10 o superior.
- Streamlit.
- Navegador web local.

Instalar dependencias:

```powershell
pip install -r requirements.txt
```

## Ejecutar localmente

```powershell
streamlit run app.py
```

Luego abrir:

```text
http://localhost:8501
```

## Consultas sugeridas

- necesito papel kraft
- quiero bolsas para delivery
- necesito cajas para alimentos
- qué productos ofrecen
- quiero empaques ecológicos
- necesito una cotización de 100 cajas para alimentos
- qué producto me recomiendas para mi negocio de delivery

## Metodología CRISP-ML + Scrum

El Sprint 3 combina CRISP-ML y Scrum. CRISP-ML guía la comprensión del problema, preparación de entradas, modelado del agente y evaluación funcional. Scrum organiza el trabajo mediante historias de usuario, backlog, incremento funcional y revisión del sprint.

## Herramienta simulada

El agente utiliza herramientas internas simuladas para demostrar integración de tools sin depender de servicios externos. Las herramientas incluidas son:

- Consulta de catálogo.
- Recomendador de productos.
- Estimador básico de cotización.
- Verificador de disponibilidad.

## Memoria a corto plazo

La memoria se implementa con `st.session_state`. Conserva los últimos mensajes, producto consultado, necesidad detectada, negocio mencionado, herramienta usada y resultado resumido. Esta memoria permite continuar una conversación comercial sin repetir todo el contexto.

## Archivos

- `app.py`: aplicación Streamlit con informe Sprint 3 y demo del agente comercial.
- `Sprint_3_Razonamiento_Herramientas.md`: contenido formal base del Sprint 3.
- `requirements.txt`: dependencias mínimas.
