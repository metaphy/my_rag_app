import chromadb

chroma_client = chromadb.Client()

collection = chroma_client.get_or_create_collection(name="city_life_docs")

documents = [
    "沈阳今天天气晴朗，最高气温25度，适合户外活动",
    "上海地铁二号线因设备故障暂时停运，建议乘客选择其他交通方式",
    "杭州西湖是著名的旅游景点，四季风景各异，吸引大量游客参观",
    "故宫是中国古代建筑的杰出代表，展现了传统宫殿建筑的精湛工艺",
    "台风'梅花'预计明晚登陆东南沿海，部分地区将有暴雨和大风"
]

collection.add(
    documents=documents,
    ids=["doc1", "doc2", "doc3", "doc4", "doc5"],
    metadatas=[
        {"category": "weather", "city": "沈阳"},
        {"category": "traffic", "city": "上海"},
        {"category": "tourism", "city": "杭州"},
        {"category": "architecture", "city": "北京"},
        {"category": "weather", "city": "东南沿海"}
    ]
)

results = collection.query(
    query_texts=["明天天气情况"],   #推荐适合旅游的城市
    n_results=2
)
ids = results['ids'][0]  
documents = results['documents'][0]
distances = results['distances'][0]

for i in range(len(ids)):
    doc_id = ids[i]
    distance = distances[i]
    document = documents[i] 
    print(f"{doc_id:<5}(Distance {distance}): {document}")
 