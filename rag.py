from vector_strories import VectorStoriesService
from langchain_community.embeddings.dashscope import DashScopeEmbeddings
import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.documents import Document
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
load_dotenv()
api_key = os.environ.get("DASHSCOPE_API_KEY")
class RagService(object):
    def __init__(self):
        self.vector_service = VectorStoriesService(embedding=DashScopeEmbeddings(dashscope_api_key=api_key, model="text-embedding-v4"))
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", "你是一个专业的智能客服，会根据提供的参考资料{context}来详细并且亲切地回答问题"),
            ("human", "{input}")
        ])
        self.chat_model = ChatTongyi(api_key=api_key)
        self.chain = self._get_chain()


    def _get_chain(self):
        retriever = self.vector_service.get_retriever()
        def format_documents(docs: list[Document]):
            if not docs:
                return "没有相关资料"
            formatted_str = ""
            for doc in docs:
                formatted_str += f"文档片段: {doc.page_content}\n文档元数据: {doc.metadata}\n\n"
            return formatted_str
        
        chain = (
            {
                "input": RunnablePassthrough(),
                "context": retriever | format_documents
            } | self.prompt_template | self.chat_model | StrOutputParser()
        )
        return chain
    

if __name__ == "__main__":
    res = RagService().chain.invoke("真丝材质（夏季连衣裙、衬衫）应该怎么洗涤？")
    print(res)