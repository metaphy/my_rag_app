import chromadb
from sentence_transformers import SentenceTransformer
from transformers import AutoModelForSequenceClassification, AutoTokenizer
import torch

 # 加载 BGE-small-zh-v1.5 模型
model = SentenceTransformer('BAAI/bge-small-zh-v1.5')
reranker_tokenizer = AutoTokenizer.from_pretrained('BAAI/bge-reranker-base')
reranker_model = AutoModelForSequenceClassification.from_pretrained('BAAI/bge-reranker-base') 

# 创建Chroma客户端
client = chromadb.PersistentClient(path="./chroma_db")

# 创建或获取集合. Make sure the collections are all saved firstly
collection = client.get_or_create_collection(name="bge_documents")

print(f"Collection count: {collection.count()}")

# 示例查询
query_text = "什么是神经网络?"
query_embedding = model.encode([query_text]).tolist()

# 在集合中搜索相似文档
results = collection.query(
    query_embeddings=query_embedding,
    n_results=10
)

# Prepare pairs for reranking
pairs = []
docs = results['documents'][0]
for doc in docs:
    pairs.append([query_text, doc])

# Rerank using bge-reranker
with torch.no_grad():
    inputs = reranker_tokenizer(
        pairs,
        padding=True,
        truncation=True,
        return_tensors='pt',
        max_length=512
    )
    scores = reranker_model(**inputs).logits.squeeze()
    scores = torch.sigmoid(scores)  # Convert to probabilities


reranked_results = sorted(zip(docs, scores), key=lambda x: x[1], reverse=True)

print("查询:", query_text)
print("重排序后的相关文档:")
for i, (doc, score) in enumerate(reranked_results[:10]):  # Show top 3
    print(f"{i+1}. [分数: {score:.3f}] {doc}")

