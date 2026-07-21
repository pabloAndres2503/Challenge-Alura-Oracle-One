# AI Document Agent

Agente de inteligencia artificial para consultar documentos en lenguaje natural. El proyecto usa un flujo RAG con LangChain, Cohere y ChromaDB para responder preguntas a partir de PDFs o archivos CSV indexados localmente.

## Tecnologias

- Python 3.10+
- LangChain
- Cohere
- ChromaDB
- Tkinter para la interfaz grafica
- pandas para el procesamiento de CSV

## Estructura del proyecto

- `agent.py`: construye la cadena RAG y expone la funcion `preguntar()`.
- `ingest.py`: procesa documentos y crea la base vectorial en `vector_store/`.
- `gui.py`: interfaz grafica sencilla para consultar el agente.
- `requirements.txt`: dependencias del proyecto.

## Requisitos previos

- Tener Python instalado.
- Crear una cuenta en Cohere y obtener una API key.
- Activar el entorno virtual del proyecto.

## Instalacion

1. Crear y activar el entorno virtual.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Instalar las dependencias.

```powershell
pip install -r requirements.txt
```

3. Crear un archivo `.env` en la raiz del proyecto con tu clave de Cohere.

```env
COHERE_API_KEY=tu_clave_aqui
```

## Como usarlo

### 1. Generar la base vectorial

El script `ingest.py` busca archivos locales para indexar. Actualmente esta preparado para trabajar con:

- `Error2.pdf`
- `PES2009-TabladePosiciones Liga PSP.csv`

Si esos archivos existen en la raiz del proyecto, puedes ejecutar:

```powershell
python ingest.py
```

Esto creara o actualizara la carpeta `vector_store/` con los vectores necesarios.

### 2. Abrir la interfaz

```powershell
python gui.py
```

La interfaz grafica permite escribir preguntas y recibir respuestas basadas en el contexto indexado.

## Funcionamiento

1. `ingest.py` carga los documentos.
2. Los fragmenta en trozos mas pequenos.
3. Genera embeddings con Cohere.
4. Guarda los vectores en ChromaDB.
5. `agent.py` recupera el contexto relevante y genera la respuesta final.

## Variables de entorno

- `COHERE_API_KEY`: clave para usar los modelos de Cohere.

## Notas

- La base vectorial se guarda localmente en `vector_store/`.
- Si cambias los documentos de entrada, vuelve a ejecutar `ingest.py`.
- El proyecto usa una interfaz de escritorio simple con Tkinter, sin servidor web.

## Solucion de problemas

- Si aparece un error de imports, verifica que este activo el entorno virtual correcto.
- Si el agente no responde, confirma que `COHERE_API_KEY` este definida y que `vector_store/` exista.
- Si cambias la estructura de los documentos, revisa las rutas dentro de `ingest.py`.

## Despliegue en Google Cloud Platform
La aplicación ejecuta una interfaz gráfica construida en **Tkinter** sobre un entorno de pantalla virtual en Linux, transmitida directamente al navegador web a través de **noVNC** mediante una regla de firewall personalizada.
![Maquina virtual que aloja la aplicacion en GCP](image.png)
![Aplicacion corriendo en linea](image-1.png)
![alt La aplicación ejecuta una interfaz gráfica construida en **Tkinter** sobre un entorno de pantalla virtual en Linux, transmitida directamente al navegador web a través de **noVNC** mediante una regla de firewall personalizada.](image-2.png)
