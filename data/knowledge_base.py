from datetime import datetime
import os
from pathlib import Path
import hashlib
from langchain_chroma import Chroma
from dotenv import load_dotenv
from langchain_community.embeddings.dashscope import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter  
load_dotenv()
api_key = os.environ.get("DASHSCOPE_API_KEY")
if not api_key:
    raise RuntimeError(
        "未找到环境变量 DASHSCOPE_API_KEY。\n"
        "项目级用法：在项目根目录创建 .env(参考 .env.example),写入：\n"
        "DASHSCOPE_API_KEY=你的key"
    )
MD5_PATH = Path(os.getenv("MD5_PATH", "./md5.txt"))
emb = DashScopeEmbeddings(dashscope_api_key=api_key, model="text-embedding-v4")

def check_md5(md5: str) -> bool:
   if not MD5_PATH.exists():
       MD5_PATH.parent.mkdir(parents=True, exist_ok=True)
       MD5_PATH.open("w", encoding="utf-8").close()
       return False
   else:
       for line in MD5_PATH.open("r", encoding="utf-8").readlines():
           if line.strip() == md5:
               return True
       return False
   
def save_md5(md5: str) -> None:
    with MD5_PATH.open("a", encoding="utf-8") as f:
         f.write(md5 + "\n")


def change_to_md5(file_str: str) -> str:
    str_bytes = file_str.encode("utf-8")
    md5_obj = hashlib.md5()
    md5_obj.update(str_bytes)
    md5_hex = md5_obj.hexdigest()
    return md5_hex


class KnowledgeBaseService(object):
    def __init__(self):
        self.db = Chroma(
            collection_name="knowledge_base",
            embedding_function=emb,
            persist_directory="./chroma_db"
        )
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=100,
            chunk_overlap=20,
            separators=["\n\n", "\n", " ", "", "。"],
            length_function=len
        )

    def upload_by_string(self, data: str, filename):
        md5_hex = change_to_md5(data)
        if check_md5(md5_hex):
            return "文件已存在知识库中"
        if len(data) > 50:
            knowledge_chunks = self.splitter.split_text(data)
        else:
            knowledge_chunks = [data]
        metadata = {
            "source": filename,
            "create_time": datetime.now().isoformat(),
            "operator": "admin"
            }
        self.db.add_texts(
            knowledge_chunks,
            metadatas = [metadata for  _ in knowledge_chunks],
        )
        save_md5(md5_hex)
        return "文件上传成功"

     

        

if __name__ == "__main__":  
     pass