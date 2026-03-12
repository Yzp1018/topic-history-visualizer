#!/usr/bin/env python3
"""
测试脚本
"""

import sys
from pathlib import Path

# 添加src目录到路径
sys.path.append(str(Path(__file__).parent / "src"))

from data_fetcher import DataFetcher
from parser import TopicParser
from summarizer import EventSummarizer
from graph_builder import GraphBuilder
from visualizer import Visualizer


def test_all():
    """测试所有模块"""
    print("🧪 测试课题历史可视化项目...")
    
    # 测试数据抓取
    print("\n1. 测试数据抓取模块...")
    fetcher = DataFetcher()
    
    # 测试GitHub搜索
    print("   - GitHub搜索...")
    repos = fetcher.search_github("machine learning", max_results=3)
    print(f"     找到 {len(repos)} 个仓库")
    
    # 测试arXiv搜索
    print("   - arXiv搜索...")
    papers = fetcher.search_arxiv("deep learning", max_results=3)
    print(f"     找到 {len(papers)} 篇论文")
    
    # 测试维基百科搜索
    print("   - 维基百科搜索...")
    wiki = fetcher.search_wikipedia("Artificial Intelligence")
    print(f"     找到页面: {wiki.get('title', '无')}")
    
    # 测试解析模块
    print("\n2. 测试解析模块...")
    parser = TopicParser()
    
    test_text = """
    生成对抗网络（GANs）由Ian Goodfellow等人在2014年提出。
    2016年，Radford等人提出了DCGAN，这是GANs的重要突破。
    2017年，Google DeepMind发布了StyleGAN。
    """
    
    info = parser.extract_key_info(test_text)
    print(f"   - 提取年份: {info['years']}")
    print(f"   - 提取人物: {info['persons'][:3]}")
    print(f"   - 提取关键词: {info['keywords'][:5]}")
    
    # 测试总结模块
    print("\n3. 测试总结模块...")
    summarizer = EventSummarizer()
    
    # 模拟数据
    github_data = [
        {'name': 'GAN', 'description': 'Generative Adversarial Networks', 'created_at': '2014-06-10', 'url': 'https://github.com/goodfeli/gan'},
    ]
    
    arxiv_data = [
        {'title': 'Generative Adversarial Networks', 'summary': 'Ian Goodfellow et al. propose GANs', 'published': '2014-06-10', 'link': 'https://arxiv.org/abs/1406.2661'},
    ]
    
    wiki_data = {
        'extract': '2014年，Ian Goodfellow提出生成对抗网络（GANs）。2016年，DCGAN取得重要突破。'
    }
    
    events = summarizer.generate_events(
        topic="GANs",
        description="生成对抗网络发展历程",
        github_data=github_data,
        arxiv_data=arxiv_data,
        wiki_data=wiki_data,
        max_events=5
    )
    
    print(f"   - 生成事件: {len(events)} 个")
    for event in events:
        print(f"     {event['year']}: {event['title']}")
    
    # 测试图谱构建
    print("\n4. 测试图谱构建模块...")
    graph_builder = GraphBuilder()
    
    nodes, edges = graph_builder.build_graph(events)
    timeline = graph_builder.build_timeline(events)
    
    print(f"   - 节点数量: {len(nodes)}")
    print(f"   - 边数量: {len(edges)}")
    print(f"   - 时间轴事件: {len(timeline)}")
    
    # 测试可视化
    print("\n5. 测试可视化模块...")
    visualizer = Visualizer()
    
    timeline_html = visualizer.create_timeline(timeline, "GANs")
    graph_html = visualizer.create_knowledge_graph(nodes, edges, "GANs")
    
    print(f"   - 时间轴HTML长度: {len(timeline_html)}")
    print(f"   - 知识图谱HTML长度: {len(graph_html)}")
    
    # 保存测试结果
    output_dir = Path("data/outputs")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # 保存JSON
    import json
    data = {
        'nodes': nodes,
        'edges': edges,
        'timeline': timeline
    }
    
    with open(output_dir / "test_graph.json", 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    # 保存HTML
    with open(output_dir / "test_timeline.html", 'w', encoding='utf-8') as f:
        f.write(timeline_html)
    
    with open(output_dir / "test_graph.html", 'w', encoding='utf-8') as f:
        f.write(graph_html)
    
    print(f"\n✅ 测试完成！")
    print(f"📁 测试文件保存在: {output_dir}")
    print(f"   - test_graph.json")
    print(f"   - test_timeline.html")
    print(f"   - test_graph.html")


if __name__ == "__main__":
    test_all()