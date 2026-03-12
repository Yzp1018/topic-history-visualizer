#!/usr/bin/env python3
"""
演示脚本 - 展示课题历史可视化项目的功能
"""

import json
from pathlib import Path

def main():
    print("🎯 课题历史可视化项目 - 功能演示")
    print("=" * 50)
    
    # 加载示例数据
    sample_file = Path("data/samples/gans_example.json")
    if sample_file.exists():
        with open(sample_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        print(f"\n📚 示例课题: {data['metadata']['topic']}")
        print(f"📊 数据来源: {data['metadata']['source_count']}")
        
        # 显示时间轴
        print(f"\n🕐 时间轴 ({len(data['timeline'])} 个事件):")
        for event in data['timeline']:
            print(f"  {event['year']}: {event['event']}")
        
        # 显示知识图谱统计
        print(f"\n🕸️ 知识图谱统计:")
        print(f"  节点数量: {len(data['nodes'])}")
        print(f"  边数量: {len(data['edges'])}")
        
        # 显示节点详情
        print(f"\n📋 节点详情:")
        for node in data['nodes'][:5]:  # 显示前5个
            print(f"  {node['year']}: {node['event']} ({node['source']})")
        
        if len(data['nodes']) > 5:
            print(f"  ... 还有 {len(data['nodes']) - 5} 个节点")
    
    # 显示项目功能
    print(f"\n🔧 项目功能:")
    print("  1. 数据抓取: GitHub、arXiv、维基百科")
    print("  2. 智能总结: AI提取关键事件和关系")
    print("  3. 图谱构建: 节点和边的关系网络")
    print("  4. 交互可视化: 时间轴 + 知识图谱")
    print("  5. 数据导出: JSON、HTML格式")
    
    # 显示使用方法
    print(f"\n🚀 使用方法:")
    print("  Web界面: streamlit run app.py")
    print("  命令行: python main.py --topic 'GANs'")
    print("  测试: python test.py")
    
    # 显示输出文件
    print(f"\n📁 输出文件:")
    print("  *_timeline.html - 交互式时间轴")
    print("  *_graph.html - 交互式知识图谱")
    print("  *_graph.json - 完整数据")
    print("  *_report.md - 详细报告")
    
    print(f"\n✅ 项目已准备就绪！")
    print(f"   项目位置: {Path.cwd()}")
    print(f"   启动命令: streamlit run app.py")
    print(f"   访问地址: http://localhost:8501")


if __name__ == "__main__":
    main()