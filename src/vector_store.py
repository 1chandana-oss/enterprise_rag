from config import QDRANT_URL, QDRANT_API_KEY

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    PointStruct,
    VectorParams,
)

from models.search_result import SearchResult


class VectorStore:

    def __init__(self):

        self.client = QdrantClient(
            url=QDRANT_URL,
            api_key=QDRANT_API_KEY,
            timeout=60,
)

    def create_collection(self, collection_name):

        collections = self.client.get_collections().collections

        names = [c.name for c in collections]

        if collection_name in names:

            print("Collection already exists.")

            return

        self.client.create_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(
                size=768,
                distance=Distance.COSINE,
            ),
        )

    def upload_embeddings(
        self,
        collection_name,
        embeddings,
        chunks,
    ):

        points = []

        for idx, (embedding, chunk) in enumerate(
            zip(embeddings, chunks)
        ):

            points.append(

                PointStruct(

                    id=idx,

                    vector=embedding.tolist(),

                    payload={
                        "chunk_id": idx,
                        "text": chunk,
                    },
                )
            )

        self.client.upsert(
            collection_name=collection_name,
            points=points,
        )

        print(f"{len(points)} vectors uploaded.")

    def search(
        self,
        collection_name,
        query_embedding,
        top_k=5,
    ):

        response = self.client.query_points(
            collection_name=collection_name,
            query=query_embedding.tolist(),
            limit=top_k,
        )

        results = []

        for point in response.points:

            results.append(

                SearchResult(

                    chunk_id=point.payload["chunk_id"],

                    text=point.payload["text"],

                    score=point.score,

                    source="qdrant",
                )
            )

        return results