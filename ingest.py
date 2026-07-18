import os
import pandas as pd
from dotenv import load_dotenv


# Importaciones de LangChain para procesamiento y vectores
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Chroma

# Elige una de estas opciones de embeddings (descomenta la que uses)
# Opción A: OpenAI (Requiere API Key de OpenAI)
# from langchain_openai import OpenAIEmbeddings
# Opción B: Cohere (Requiere API Key de Cohere, gratis y muy recomendada)
from langchain_cohere import CohereEmbeddings

# Cargar variables de entorno (API Keys)
load_dotenv()

# Configurar el directorio donde se guardarán los vectores localmente
VECTOR_DB_DIR = "./vector_store"

def process_pdf(file_path):
    """Carga y divide un PDF usando el cargador optimizado de LangChain."""
    print(f"📄 Procesando PDF: {file_path}...")
    loader = PyPDFLoader(file_path)
    documents = loader.load()

    # Fragmentación (Chunking): Dividimos el texto para que el LLM lo procese mejor
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,       # Tamaño máximo de caracteres por fragmento (~250 tokens)
        chunk_overlap=150      # Superposición para no perder contexto entre fragmentos
    )
    chunks = text_splitter.split_documents(documents)
    print(f"✅ PDF dividido en {len(chunks)} fragmentos.")
    return chunks


def process_csv(file_path):
    """Carga un CSV y convierte cada fila en un documento para indexar."""
    print(f"📊 Procesando CSV: {file_path}...")
    df = pd.read_csv(file_path)

    chunks = []
    # Convertimos cada fila en un texto descriptivo para que el LLM lo entienda
    for index, row in df.iterrows():
        # Ejemplo: "Fila 1: Equipo: Real Madrid, Puntos: 80, Posición: 1"
        row_text = ", ".join([f"{col}: {val}" for col, val in row.items()])

        # Estructuramos como un "Documento" compatible con LangChain
        from langchain_core.documents import Document
        doc = Document(
            page_content=row_text,
            metadata={"source": file_path, "row": index}
        )
        chunks.append(doc)

    print(f"✅ CSV convertido en {len(chunks)} filas indexables.")
    return chunks


def create_vector_store(chunks, db_directory):
    """Genera embeddings y los almacena en una base de datos vectorial local."""
    print("🧠 Inicializando modelo de Embeddings...")

    # Usaremos Cohere en este ejemplo (puedes cambiarlo por OpenAI u HuggingFace)
    # Asegúrate de tener COHERE_API_KEY en tu archivo .env
    embeddings = CohereEmbeddings(model="embed-multilingual-v3.0")

    print("💾 Guardando vectores en la base de datos local (Chroma)...")
    # Creamos y persistimos la base de datos en disco
    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=db_directory
    )
    print(f"🚀 ¡Éxito! Base de datos vectorial guardada en '{db_directory}'")
    return vector_db


# --- Flujo de Ejecución Principal ---
if __name__ == "__main__":
    all_chunks = []

    # 1. Procesar PDF si existe
    pdf_path = 'Error2.pdf'
    if os.path.exists(pdf_path):
        pdf_chunks = process_pdf(pdf_path)
        all_chunks.extend(pdf_chunks)

    # 2. Procesar CSV si existe
    csv_path = 'PES2009-TabladePosiciones Liga PSP.csv'
    if os.path.exists(csv_path):
        csv_chunks = process_csv(csv_path)
        all_chunks.extend(csv_chunks)

    # 3. Vectorizar y almacenar todo
    if all_chunks:
        create_vector_store(all_chunks, VECTOR_DB_DIR)
    else:
        print("❌ No se encontraron archivos para procesar.")