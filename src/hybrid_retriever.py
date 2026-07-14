from rank_bm25 import BM25Okapi
from models.search_result import SearchResult


class HybridRetriever:

    def __init__(self, chunks, vector_store):

        self.chunks = chunks
        self.vector_store = vector_store

        tokenized_chunks = [
            chunk.lower().split()
            for chunk in chunks
        ]

        self.bm25 = BM25Okapi(tokenized_chunks)

    def bm25_search(self, query, top_k=10):

        tokenized_query = query.lower().split()

        scores = self.bm25.get_scores(tokenized_query)

        ranked = sorted(
            enumerate(scores),
            key=lambda x: x[1],
            reverse=True
        )

        return ranked[:top_k]

    def reciprocal_rank_fusion(
        self,
        bm25_results,
        semantic_results,
        k=60
    ):

        scores = {}

        # BM25 contribution
        for rank, (idx, _) in enumerate(bm25_results):
            scores[idx] = scores.get(idx, 0) + 1 / (k + rank + 1)

        # Semantic contribution
        for rank, result in enumerate(semantic_results):
            idx = result.chunk_id
            scores[idx] = scores.get(idx, 0) + 1 / (k + rank + 1)

        fused = sorted(
            scores.items(),
            key=lambda x: x[1],
            reverse=True
        )

        return fused

    def search(
        self,
        question,
        query_embedding,
        collection_name="research_papers",
        top_k=5,
    ):

        bm25_results = self.bm25_search(
            question,
            top_k=top_k * 2
        )

        semantic_results = self.vector_store.search(
            collection_name,
            query_embedding,
            top_k=top_k * 2
        )

        fused = self.reciprocal_rank_fusion(
            bm25_results,
            semantic_results
        )

        final_results = []

        for chunk_id, score in fused[:top_k]:

            final_results.append(
                SearchResult(
                    chunk_id=chunk_id,
                    score=score,
                    source="hybrid",
                    text=self.chunks[chunk_id]
                )
            )

        return final_results