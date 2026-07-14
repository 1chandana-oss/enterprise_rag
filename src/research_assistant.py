from embedder import Embedder
from vector_store import VectorStore
from llm.generator import Generator
from chat_memory import ChatMemory
from hybrid_retriever import HybridRetriever
from reranker import Reranker

class ResearchAssistant:

    def __init__(self, chunks):

          self.memory = ChatMemory()

          print("Loading models...")

          self.embedder = Embedder()

          self.store = VectorStore()

          self.hybrid = HybridRetriever(
              chunks,
              self.store
    )
          self.reranker = Reranker()

          self.generator = Generator()

          print("Ready!")

    def ask(
        self,
        question,
        collection_name="research_papers",
        top_k=5,
    ):

        query_embedding = self.embedder.encode(
            [question]
        )[0]

        results = self.hybrid.search(
            question=question,
            query_embedding=query_embedding,
            collection_name=collection_name,
            top_k=top_k * 2,
)

        results = self.reranker.rerank(
         query=question,
         results=results,
          top_k=top_k
)
        history = self.memory.get_history()

        try:
            answer = self.generator.generate(
        question,
        results,
        history
    )

        except Exception as e:

            answer = f"""
        Gemini API Error

        {str(e)}

         Retrieved Context:

"""

            for i, result in enumerate(results, 1):

                 answer += f"""

        Document {i}

       Chunk {result.chunk_id}

       {result.text[:300]}

----------------------------------------
"""

        self.memory.add(
            "User",
            question
)

        self.memory.add(
            "Assistant",
             answer
)

        return answer, results