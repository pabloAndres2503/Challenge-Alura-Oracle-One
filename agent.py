from langchain_cohere import ChatCohere, CohereEmbeddings
from langchain_cohere import ChatCohere, CohereEmbeddings
#from langchain_community.vectorstores import Chroma
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

# 1. Preparar el Retriever con el modelo de embeddings
embeddings = CohereEmbeddings(model="embed-multilingual-v3.0")
vector_db = Chroma(persist_directory='./vector_store', embedding_function=embeddings)
retriever = vector_db.as_retriever(search_kwargs={"k": 5})

# 2. Configurar el LLM con un modelo actual de la familia Command
# Usamos la versión con fecha específica que suele ser la de largo soporte
llm = ChatCohere(model="command-r-plus-08-2024", temperature=0.2)

# 3. Definir el Prompt con LCEL
template = """Eres un asistente experto. Responde la pregunta basándote únicamente en el contexto proporcionado.
Si no sabes la respuesta basándote en el contexto, di que no lo sabes, no intentes inventar.

Contexto:
{context}

Pregunta: {question}
"""
prompt = ChatPromptTemplate.from_template(template)

# 4. Construir la cadena LCEL
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

# 5. Función de interacción
def preguntar(pregunta):
    try:
        # Eliminamos la impresión aquí para que la interfaz de chat maneje la visualización
        respuesta = rag_chain.invoke(pregunta)
        return respuesta # Ahora la función devuelve la respuesta
    except Exception as e:
        print(f"❌ Error al procesar la consulta: {e}")
        return "Hubo un error al procesar tu pregunta. Por favor, intenta de nuevo."
