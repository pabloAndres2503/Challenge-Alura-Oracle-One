# Contexto del Proyecto: AI Document Agent
Construir un agente de inteligencia artificial que pueda responder preguntas en lenguaje natural sobre documentos internos de una empresa.

## Stack Tecnológico
- Python 3.10+
- LangChain (para orquestación RAG) haciendo uso de LCEL y las ultimas actualizaciones de la libreria
- ChromaDB (Vector Store local en memoria)
- FastAPI / Streamlit (Capa de servidor/UI)
- Cohere API (LLM)

## Directrices de Código
- Mantén el código simple, modular y fácil de leer.
- Prefiere el uso de variables de entorno (.env) para credenciales.
- Agrega tipado estático (Type Hints) en Python siempre que sea posible.
- No generes interfaces visuales complejas; prioriza la funcionalidad del agente.