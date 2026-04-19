# RAG 知识库问答（服装场景）

这是一个基于 **Streamlit + LangChain + Chroma** 的轻量 RAG（Retrieval-Augmented Generation，检索增强生成）问答项目。

- 向量检索：本地持久化 **Chroma**（`./chroma_db`）
- Embedding：阿里云 DashScope `text-embedding-v4`
- 对话模型：通义（Tongyi）
- 场景示例：尺码推荐 / 洗涤养护 / 颜色选择

---

## 功能

- **聊天式问答**：在网页中输入问题，系统会从知识库检索相关片段作为参考资料，再由大模型生成回答。
- **知识库更新**：支持在网页上传文件（txt/pdf/docx），将内容切分后写入向量库，并用 MD5 做简单去重。

---

## 目录结构

```
.
├─ app_qa.py                 # Streamlit 聊天问答入口
├─ rag.py                    # RAG 链（检索 + Prompt + 模型 + 输出解析）
├─ vector_strories.py        # Chroma 向量库封装（Retriever）
├─ chroma_db/                # Chroma 持久化目录（向量库数据）
├─ data/
│  ├─ app_file_uploader.py   # Streamlit 知识库上传入口
│  └─ knowledge_base.py      # 入库：切分、去重、写入 Chroma
├─ md5.txt                   # 上传文件内容的 MD5 记录（用于去重）
├─ 尺码推荐.txt
├─ 洗涤养护.txt
└─ 颜色选择.txt
```

---

## 环境准备

### 1) 配置 API Key

项目通过环境变量读取 DashScope Key。

在项目根目录创建 `.env` 文件：

```env
DASHSCOPE_API_KEY=你的key
```


### 2) 安装依赖

如果你已经有虚拟环境（例如 `.venv`），先激活后再安装。

```bash
pip install -U streamlit langchain langchain-core langchain-community langchain-chroma langchain-text-splitters python-dotenv
```

> 具体依赖版本可根据你的环境/报错信息再做固定（pin）。

---

## 运行方式

### 启动问答页面

在项目根目录执行：

```bash
streamlit run app_qa.py
```

如果系统提示找不到 `streamlit`，用更稳的方式：

```bash
python -m streamlit run app_qa.py
```

### 启动知识库上传页面

```bash
streamlit run data/app_file_uploader.py
```

上传文件后会进行：
- 文本切分（`RecursiveCharacterTextSplitter`）
- 写入向量库（Chroma）
- 记录 MD5 防止重复上传

---

## RAG 流程说明（简要）

在 `rag.py` 中，核心链路可以理解为：

1. 用户输入问题（`input`）
2. 用 retriever 到向量库检索相关文档片段（`context`）
3. 把 `{input}` 与 `{context}` 填进 Prompt
4. 交给通义模型生成回答
5. 用 `StrOutputParser()` 把模型输出转为纯字符串

---

## 常见问题

### 1) 为什么会出现“找不到环境变量 DASHSCOPE_API_KEY”？

说明 `.env` 没有配置或没有被正确加载。请确认：
- `.env` 放在项目根目录
- 内容为 `DASHSCOPE_API_KEY=...`

- ## 项目运行截图<img width="1076" height="831" alt="屏幕截图 2026-04-19 214431" src="https://github.com/user-attachments/assets/0376311f-fcdb-484a-abc7-a5b960dbcf04" />


