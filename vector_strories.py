from langchain_chroma import Chroma


class VectorStoriesService(object):
    def __init__(self, embedding):
        self.emb = embedding
        self.vector_store = Chroma(
            collection_name="knowledge_base",
            embedding_function=embedding,
            persist_directory="./chroma_db"
        )
    def get_retriever(self):
        return self.vector_store.as_retriever(search_kwargs={"k": 1})
    

if __name__ == "__main__":
 pass
 
        