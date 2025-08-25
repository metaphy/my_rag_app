import chromadb
from sentence_transformers import SentenceTransformer

# 加载 BGE-small-zh-v1.5 模型
model = SentenceTransformer('BAAI/bge-small-zh-v1.5')

# 准备示例数据
documents = [
    "人工智能是计算机科学的一个分支，它致力于创建能够执行通常需要人类智能的任务的机器。",
    "机器学习是人工智能的一个子集，它使计算机能够在没有明确编程的情况下学习和做出决策。",
    "深度学习是机器学习的一个特定子领域，它使用神经网络模拟人脑的工作方式。",
    "自然语言处理(NLP)是人工智能的一个分支，专注于使计算机能够理解、解释和生成人类语言。",
    "计算机视觉是人工智能的一个领域，使计算机能够从图像和视频中提取信息和见解。",
    "强化学习是一种机器学习方法，其中代理通过与环境交互并通过试错接收奖励来学习。",
    "神经网络是一系列算法，旨在通过模拟人脑运作方式来识别数据中的模式。",
    "Transformer是一种深度学习模型架构，专门设计用于处理序列数据，如自然语言文本。",
    "BERT是由Google开发的一种Transformer模型，它在各种自然语言处理任务中取得了突破性成果。",
    "向量数据库是专门为高效存储和查询高维向量数据而设计的数据库。"
]

# 为文档生成ID
document_ids = [f"doc_{i}" for i in range(len(documents))]

# 生成嵌入向量
embeddings = model.encode(documents).tolist()

# 创建Chroma客户端
client = chromadb.PersistentClient(
    path="./chroma_db"
)

# 创建或获取集合
collection = client.get_or_create_collection(name="bge_documents")

# 将文档和嵌入添加到集合中
collection.add(
    documents=documents,
    embeddings=embeddings,
    ids=document_ids
)
print("数据已成功保存到Chroma DB!")

# 示例查询
query_text = "什么是神经网络?"
query_embedding = model.encode([query_text]).tolist()

# 在集合中搜索相似文档
results = collection.query(
    query_embeddings=query_embedding,
    n_results=2
)
 
print("查询:", query_text) 
for i, doc in enumerate(results['documents'][0]):
    print(f"{i+1}: {doc} (ID: {results['ids'][0][i]})")