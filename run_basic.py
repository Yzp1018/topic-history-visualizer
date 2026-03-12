#!/usr/bin/env python3
"""
简化版启动脚本 - 基础功能演示
"""

import json
from pathlib import Path

def main():
    print("🎯 课题历史可视化项目 - 基础演示")
    print("=" * 50)
    
    # 加载示例数据
    sample_file = Path("data/samples/gans_example.json")
    if sample_file.exists():
        with open(sample_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        print(f"\n📚 示例课题: {data['metadata']['topic']}")
        
        # 显示时间轴
        print(f"\n🕐 时间轴 ({len(data['timeline'])} 个事件):")
        for event in data['timeline']:
            print(f"  {event['year']}: {event['event']}")
        
        # 显示知识图谱统计
        print(f"\n🕸️ 知识图谱统计:")
        print(f"  节点数量: {len(data['nodes'])}")
        print(f"  边数量: {len(data['edges'])}")
        
        # 保存简化版HTML
        save_simplified_html(data)
        
        print(f"\n✅ 演示完成！")
        print(f"   查看时间轴: data/outputs/simplified_timeline.html")
        print(f"   查看图谱: data/outputs/simplified_graph.html")


def save_simplified_html(data):
    """保存简化版HTML"""
    output_dir = Path("data/outputs")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # 简化版时间轴HTML
    timeline_html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>{data['metadata']['topic']} - 时间轴</title>
    <meta charset="UTF-8">
    <style>
        body {{ font-family: Arial; margin: 20px; }}
        .timeline {{ max-width: 800px; margin: 0 auto; }}
        .event {{ 
            padding: 10px; 
            margin: 10px 0; 
            background: #f0f0f0; 
            border-left: 4px solid #4ECDC4;
            cursor: pointer;
        }}
        .event:hover {{ background: #e0e0e0; }}
        .year {{ font-weight: bold; color: #333; }}
        .title {{ color: #666; }}
    </style>
</head>
<body>
    <h1>{data['metadata']['topic']} - 发展时间轴</h1>
    <div class="timeline">
"""
    
    for event in data['timeline']:
        timeline_html += f"""
        <div class="event" onclick="alert('{event.get('description', '无描述')}')">
            <span class="year">{event['year']}</span> - 
            <span class="title">{event['event']}</span>
        </div>
"""
    
    timeline_html += """
    </div>
</body>
</html>
"""
    
    # 保存时间轴
    with open(output_dir / "simplified_timeline.html", 'w', encoding='utf-8') as f:
        f.write(timeline_html)
    
    # 简化版知识图谱HTML
    graph_html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>{data['metadata']['topic']} - 知识图谱</title>
    <meta charset="UTF-8">
    <style>
        body {{ font-family: Arial; margin: 20px; }}
        .graph {{ 
            max-width: 800px; 
            margin: 0 auto; 
            text-align: center;
        }}
        .node {{ 
            display: inline-block; 
            padding: 10px 20px; 
            margin: 10px; 
            background: #4ECDC4; 
            color: white; 
            border-radius: 20px;
            cursor: pointer;
        }}
        .node:hover {{ background: #45B7D1; }}
        .edge {{ 
            color: #999; 
            font-size: 12px;
        }}
    </style>
</head>
<body>
    <h1>{data['metadata']['topic']} - 知识图谱</h1>
    <div class="graph">
        <h2>节点</h2>
"""
    
    for node in data['nodes']:
        graph_html += f"""
        <div class="node" onclick="alert('{node.get('description', '无描述')}')">
            {node['year']}: {node['event']}
        </div>
"""
    
    graph_html += """
        <h2>关系</h2>
        <div style="text-align: left; margin: 20px;">
"""
    
    for edge in data['edges']:
        source_node = next((n for n in data['nodes'] if n['id'] == edge['source']), None)
        target_node = next((n for n in data['nodes'] if n['id'] == edge['target']), None)
        if source_node and target_node:
            graph_html += f"""
            <div class="edge">
                {source_node['event']} → {target_node['event']} ({edge['relation']})
            </div>
"""
    
    graph_html += """
        </div>
    </div>
</body>
</html>
"""
    
    # 保存知识图谱
    with open(output_dir / "simplified_graph.html", 'w', encoding='utf-8') as f:
        f.write(graph_html)


if __name__ == "__main__":
    main()