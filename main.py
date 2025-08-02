import streamlit as st
from streamlit_agraph import agraph, Node, Edge, Config
import networkx as nx
import arxiv

# 1. 获取 arXiv 论文数据
def fetch_papers(query="GraphRAG", max_results=5):
    search = arxiv.Search(query=query, max_results=max_results)
    return [result for result in search.results()]

# 2. 构建论文关系图
G = nx.DiGraph()
papers = fetch_papers()

for paper in papers:
    G.add_node(paper.entry_id, label=paper.title, year=paper.published.year)

# 3. 模拟引用关系（实际需用 Semantic Scholar API）
for i in range(len(papers)):
    for j in range(i+1, len(papers)):
        G.add_edge(papers[i].entry_id, papers[j].entry_id)

# 4. 转换为 Streamlit AGraph 格式
nodes = [Node(id=node, label=f"{G.nodes[node]['label']}\n({G.nodes[node]['year']})") for node in G.nodes()]
edges = [Edge(source=u, target=v) for u, v in G.edges()]

# 5. 可视化
st.title("arXiv 论文关系图谱")
agraph(nodes, edges, Config(height=600, width="100%", directed=True))