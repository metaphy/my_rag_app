import chromadb
from sentence_transformers import SentenceTransformer
from transformers import AutoModelForSequenceClassification, AutoTokenizer
import torch

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from appconfig import COLLECTION_NAME

# 加载 BGE-small-zh-v1.5 模型
model = SentenceTransformer('BAAI/bge-small-zh-v1.5')
reranker_tokenizer = AutoTokenizer.from_pretrained('BAAI/bge-reranker-base')
reranker_model = AutoModelForSequenceClassification.from_pretrained('BAAI/bge-reranker-base') 
client = chromadb.PersistentClient(path="./chroma_db") 

def query_data(query_text): 
    collection = client.get_or_create_collection(name=COLLECTION_NAME)
    print(f"Chroma DB documents count: {collection.count()}")

    query_embedding = model.encode([query_text]).tolist()
    
    # 在集合中搜索相似文档
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=20
    )
    
    # print("查询:", query_text) 
    # for i, doc in enumerate(results['documents'][0]):
    #     print(f"{i+1}: {doc} (ID: {results['ids'][0][i]})")

    return results['documents'][0][:5]

    # pairs = []
    # docs = results['documents'][0]
    # for doc in docs:
    #     pairs.append([query_text, doc])

    # # Rerank using bge-reranker
    # with torch.no_grad():
    #     inputs = reranker_tokenizer(
    #         pairs,
    #         padding=True,
    #         truncation=True,
    #         return_tensors='pt',
    #         max_length=512
    #     )
    #     scores = reranker_model(**inputs).logits.squeeze()
    #     scores = torch.sigmoid(scores)  # Convert to probabilities


    # # from 20 rows and picked the top 5 for GenAI   
    # reranked_results = sorted(zip(docs, scores), key=lambda x: x[1], reverse=True)
    # # for i, (doc, score) in enumerate(reranked_results[:5]):
    # #     print(f"[Reranked {i+1}] {doc} (Score: {score:.4f})")

    # return reranked_results[:5]

if __name__ == "__main__":
    query_text = "大数据的未来发展趋势" 
    query_data(query_text)
