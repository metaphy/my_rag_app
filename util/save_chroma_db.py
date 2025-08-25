import chromadb
from sentence_transformers import SentenceTransformer
from langchain.text_splitter import RecursiveCharacterTextSplitter
from load_mysql_data import query_data

import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from appconfig import COLLECTION_NAME

# 加载 BGE-small-zh-v1.5 模型
model = SentenceTransformer('BAAI/bge-small-zh-v1.5')
client = chromadb.PersistentClient(path="./chroma_db")
text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,  # 每个块的最大字符数
        chunk_overlap=50,  # 块之间的重叠字符数
        length_function=len,
    )

def remove_collection():
    collections = client.list_collections()

    for collection in collections:
        print(f"Existing collection name: {collection.name}")
        if collection.name == COLLECTION_NAME:
            client.delete_collection(COLLECTION_NAME)
            break

# Run only once that would be fine
def save_data():
    results = query_data()
    if not results:
        print("No data found.")
        return 
        
    remove_collection() # remove existing collection which has the same name
    collection = client.get_or_create_collection(name=COLLECTION_NAME)

    documents = []
    document_ids = []
    embeddings = []
    i = 0
    while i < len(results):
        row = results[i]
        doc_id = str(row['id'])
        title = row['title']
        pub_date = row['pub_date']
        category = row['category'] if row['category'] else "N/A"
        content = row['content']
        
        # 拆分content 
        chunks = text_splitter.split_text(content)
        chunk_embeddings = model.encode(chunks).tolist()
        chunk_ids = [f"{doc_id}_chunk_{j}" for j in range(len(chunks))]

        documents.extend(chunks)
        document_ids.extend(chunk_ids) 
        embeddings.extend(chunk_embeddings)

        i += 1
        if i % 1000 == 0:
            print(f'Saving data {i} ...')
            collection.add(
                documents=documents,
                embeddings=embeddings,
                ids=document_ids
            )
            documents = []
            document_ids = []
            embeddings = []

    if i % 1000 > 0: 
        collection.add(
            documents=documents,
            embeddings=embeddings,
            ids=document_ids
        )

    print("数据已成功保存到Chroma DB!") 

if __name__ == "__main__":
    save_data()