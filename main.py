#!/usr/bin/env python3
"""
课题历史可视化项目 - 命令行主程序
"""

import argparse
import json
import os
import sys
from pathlib import Path
from datetime import datetime

# 添加src目录到路径
sys.path.append(str(Path(__file__).parent / "src"))

from data_fetcher import DataFetcher
from parser import TopicParser
from summarizer import EventSummarizer
from graph_builder import GraphBuilder
from visualizer import Visualizer


def main():
    parser = argparse.ArgumentParser(description="课题历史可视化工具")
    parser.add_argument("--topic", type=str, required=True, help="课题名称")
    parser.add_argument("--description", type=str, help="课题说明文本")
    parser.add_argument("--pdf", type=str, help="PDF文件路径")
    parser.add_argument("--output", type=str, default="./data/outputs", help="输出目录")
    parser.add_argument("--max-events", type=int, default=20, help="最大事件数量")
    parser.add_argument("--verbose", action="store_true", help="详细输出")
    
    args = parser.parse_args()
    
    # 创建输出目录
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"🚀 开始处理课题: {args.topic}")
    print(f"📁 输出目录: {output_dir}")
    
    # Step 1: 数据抓取
    print("\n📊 Step 1: 抓取网络资料...")
    fetcher = DataFetcher()
    
    # 抓取GitHub相关项目
    github_data = fetcher.search_github(args.topic)
    print(f"  - 找到 {len(github_data)} 个GitHub项目")
    
    # 抓取arXiv论文
    arxiv_data = fetcher.search_arxiv(args.topic)
    print(f"  - 找到 {len(arxiv_data)} 篇arXiv论文")
    
    # 抓取维基百科
    wiki_data = fetcher.search_wikipedia(args.topic)
    print(f"  - 找到维基百科页面: {wiki_data.get('title', '无')}")
    
    # 解析PDF（如果有）
    pdf_content = ""
    if args.pdf and os.path.exists(args.pdf):
        print(f"  - 解析PDF文件: {args.pdf}")
        pdf_content = fetcher.parse_pdf(args.pdf)
    
    # Step 2: 解析课题说明
    print("\n🔍 Step 2: 解析课题说明...")
    parser_obj = TopicParser()
    
    # 合并所有文本内容
    all_text = args.description or ""
    all_text += f"\n\nGitHub项目: {json.dumps(github_data, ensure_ascii=False)[:1000]}"
    all_text += f"\n\narXiv论文: {json.dumps(arxiv_data, ensure_ascii=False)[:1000]}"
    if pdf_content:
        all_text += f"\n\nPDF内容: {pdf_content[:2000]}"
    
    # 提取关键信息
    key_info = parser_obj.extract_key_info(all_text)
    print(f"  - 提取关键信息: {len(key_info)} 项")
    
    # Step 3: AI总结事件
    print("\n🤖 Step 3: AI总结关键事件...")
    summarizer = EventSummarizer()
    
    # 生成事件列表
    events = summarizer.generate_events(
        topic=args.topic,
        description=args.description,
        github_data=github_data,
        arxiv_data=arxiv_data,
        wiki_data=wiki_data,
        max_events=args.max_events
    )
    print(f"  - 生成 {len(events)} 个关键事件")
    
    # Step 4: 构建知识图谱
    print("\n🗺️ Step 4: 构建知识图谱...")
    graph_builder = GraphBuilder()
    
    # 构建节点和边
    nodes, edges = graph_builder.build_graph(events)
    print(f"  - 节点数量: {len(nodes)}")
    print(f"  - 边数量: {len(edges)}")
    
    # 生成时间轴
    timeline = graph_builder.build_timeline(events)
    print(f"  - 时间轴事件: {len(timeline)}")
    
    # Step 5: 保存数据
    print("\n💾 Step 5: 保存数据...")
    
    # 保存JSON数据
    data = {
        "metadata": {
            "topic": args.topic,
            "created_at": datetime.now().isoformat(),
            "source_count": {
                "github": len(github_data),
                "arxiv": len(arxiv_data),
                "wiki": 1 if wiki_data else 0
            }
        },
        "nodes": nodes,
        "edges": edges,
        "timeline": timeline
    }
    
    json_file = output_dir / f"{args.topic.replace(' ', '_')}_graph.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"  - 保存图谱数据: {json_file}")
    
    # 保存事件详情
    events_file = output_dir / f"{args.topic.replace(' ', '_')}_events.json"
    with open(events_file, 'w', encoding='utf-8') as f:
        json.dump(events, f, ensure_ascii=False, indent=2)
    print(f"  - 保存事件数据: {events_file}")
    
    # Step 6: 生成可视化
    print("\n🎨 Step 6: 生成可视化...")
    visualizer = Visualizer()
    
    # 生成时间轴HTML
    timeline_html = visualizer.create_timeline(timeline, args.topic)
    timeline_file = output_dir / f"{args.topic.replace(' ', '_')}_timeline.html"
    with open(timeline_file, 'w', encoding='utf-8') as f:
        f.write(timeline_html)
    print(f"  - 保存时间轴: {timeline_file}")
    
    # 生成知识图谱HTML
    graph_html = visualizer.create_knowledge_graph(nodes, edges, args.topic)
    graph_file = output_dir / f"{args.topic.replace(' ', '_')}_graph.html"
    with open(graph_file, 'w', encoding='utf-8') as f:
        f.write(graph_html)
    print(f"  - 保存知识图谱: {graph_file}")
    
    # 生成综合报告
    report_file = output_dir / f"{args.topic.replace(' ', '_')}_report.md"
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(generate_report(args.topic, events, nodes, edges))
    print(f"  - 保存报告: {report_file}")
    
    print(f"\n✅ 完成！所有文件已保存到: {output_dir}")
    print(f"\n📊 查看结果:")
    print(f"  - 时间轴: {timeline_file}")
    print(f"  - 知识图谱: {graph_file}")
    print(f"  - JSON数据: {json_file}")
    print(f"  - 详细报告: {report_file}")


def generate_report(topic, events, nodes, edges):
    """生成Markdown报告"""
    report = f"""# {topic} 课题历史可视化报告

## 概述
本报告展示了 {topic} 的发展历程和关键事件。

## 关键事件 ({len(events)}个)

"""
    
    for i, event in enumerate(events, 1):
        report += f"### {i}. {event.get('year', '未知')} - {event.get('title', '未知')}\n"
        report += f"- **描述**: {event.get('description', '无')}\n"
        report += f"- **人物/团队**: {event.get('person', '未知')}\n"
        report += f"- **来源**: {event.get('source', '无')}\n"
        report += f"- **链接**: {event.get('link', '无')}\n\n"
    
    report += f"""## 知识图谱统计
- **节点数量**: {len(nodes)}
- **边数量**: {len(edges)}
- **时间跨度**: {min([n.get('year', 9999) for n in nodes])} - {max([n.get('year', 0) for n in nodes])}

## 可视化文件
- 时间轴: `*_timeline.html`
- 知识图谱: `*_graph.html`
- JSON数据: `*_graph.json`

## 使用方法
1. 打开HTML文件在浏览器中查看
2. 点击节点查看事件详情
3. 点击边查看事件关系
4. 使用JSON数据进行进一步分析

---
*生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*
"""
    
    return report


if __name__ == "__main__":
    main()