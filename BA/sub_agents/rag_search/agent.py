import os
from google.adk.agents import Agent
from google.adk.tools.retrieval.vertex_ai_rag_retrieval import VertexAiRagRetrieval
from vertexai.preview import rag
from dotenv import load_dotenv
from ...prompt import RAG_SEARCH_PROMPT

load_dotenv()

ask_vertex_retrieval = VertexAiRagRetrieval(
    name='retrieve_rag_documentation',
    description=(
        'Use this tool to retrieve documentation and reference materials for the question from the RAG corpus,'
    ),
    rag_resources=[rag.RagResource(
        # please fill in your own rag corpus
        # here is a sample rag corpus for testing purpose
        # e.g. projects/123/locations/us-central1/ragCorpora/456
        rag_corpus=os.environ.get("RAG_CORPUS_ID")
    )],
    similarity_top_k=10,
    vector_distance_threshold=0.6,
)

rag_search_agent = Agent(
    model='gemini-2.5-flash',
    name='ask_rag_agent',
    instruction=RAG_SEARCH_PROMPT,
    tools=[ask_vertex_retrieval,]
)