from sentence_transformers import SentenceTransformer


class Embedder:
    """
    Wrapper around SentenceTransformer.
    """

    def __init__(self,
                 model_name="BAAI/bge-base-en-v1.5"):

        self.model = SentenceTransformer(model_name)

    def encode(self, texts):

        return self.model.encode(
            texts,
            batch_size=16,
            show_progress_bar=True,
            convert_to_numpy=True
        )