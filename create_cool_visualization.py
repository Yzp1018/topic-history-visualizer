#!/usr/bin/env python3
"""
创建酷炫的知识图谱可视化
"""

import json
from pathlib import Path

def create_cool_timeline(data):
    """创建酷炫时间轴"""
    
    # 准备数据
    timeline_data = json.dumps(data['timeline'], ensure_ascii=False)
    
    html_template = """
<!DOCTYPE html>
<html>
<head>
    <title>{title} - 酷炫时间轴</title>
    <meta charset="UTF-8">
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        body {{
            font-family: 'Arial', sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: rgba(255,255,255,0.95);
            border-radius: 20px;
            padding: 30px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        }}
        h1 {{
            text-align: center;
            color: #333;
            margin-bottom: 30px;
            font-size: 2.5em;
        }}
        #timeline {{
            width: 100%;
            height: 500px;
        }}
        .event-info {{
            margin-top: 20px;
            padding: 20px;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            border-radius: 10px;
            display: none;
        }}
        .event-info.active {{
            display: block;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 {title} - 酷炫时间轴</h1>
        <div id="timeline"></div>
        <div id="event-info" class="event-info"></div>
    </div>

    <script>
        var timelineData = {timeline_data};
        
        var years = timelineData.map(d => d.year);
        var events = timelineData.map(d => d.event);
        
        var data = [{{
            x: years,
            y: events,
            mode: 'markers+text',
            type: 'scatter',
            text: events,
            textposition: 'top center',
            marker: {{
                size: 15,
                color: years.map((year, i) => 'rgb(' + (102 + i*8) + ',' + (126 + i*5) + ',' + (234 - i*3) + ')'),
                line: {{ color: 'white', width: 2 }}
            }},
            hoverinfo: 'text',
            hovertext: timelineData.map(d => d.year + ': ' + d.event)
        }}];
        
        var layout = {{
            title: '{title} 发展时间轴',
            xaxis: {{ title: '年份', dtick: 5 }},
            yaxis: {{ title: '事件' }},
            height: 500,
            margin: {{l: 150, r: 50, t: 50, b: 50}}
        }};
        
        Plotly.newPlot('timeline', data, layout);
        
        document.getElementById('timeline').on('plotly_click', function(data) {{
            var point = data.points[0];
            var event = timelineData[point.pointNumber];
            
            var infoDiv = document.getElementById('event-info');
            infoDiv.innerHTML = '<h2>' + event.year + ' - ' + event.event + '</h2>' +
                               '<p><strong>描述:</strong> ' + (event.description || '无') + '</p>' +
                               '<p><strong>来源:</strong> ' + (event.source || '未知') + '</p>';
            infoDiv.classList.add('active');
        }});
    </script>
</body>
</html>
""".format(
        title=data['metadata']['topic'],
        timeline_data=timeline_data
    )
    
    return html_template


def create_cool_graph(data):
    """创建酷炫知识图谱"""
    
    # 准备数据
    nodes_data = json.dumps(data['nodes'], ensure_ascii=False)
    edges_data = json.dumps(data['edges'], ensure_ascii=False)
    
    html_template = """
<!DOCTYPE html>
<html>
<head>
    <title>{title} - 酷炫知识图谱</title>
    <meta charset="UTF-8">
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        body {{
            font-family: 'Arial', sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
            min-height: 100vh;
        }}
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: rgba(255,255,255,0.95);
            border-radius: 20px;
            padding: 30px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
        }}
        h1 {{
            text-align: center;
            color: #333;
            margin-bottom: 30px;
            font-size: 2.5em;
        }}
        #graph {{
            width: 100%;
            height: 700px;
        }}
        .node-info {{
            margin-top: 20px;
            padding: 20px;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            border-radius: 10px;
            display: none;
        }}
        .node-info.active {{
            display: block;
        }}
        .stats {{
            display: flex;
            justify-content: space-around;
            margin-top: 20px;
        }}
        .stat-box {{
            background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
            color: white;
            padding: 15px 25px;
            border-radius: 10px;
            text-align: center;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🕸️ {title} - 酷炫知识图谱</h1>
        <div id="graph"></div>
        <div id="node-info" class="node-info"></div>
        <div class="stats">
            <div class="stat-box">
                <div style="font-size: 24px; font-weight: bold;">{node_count}</div>
                <div style="font-size: 12px;">节点数量</div>
            </div>
            <div class="stat-box">
                <div style="font-size: 24px; font-weight: bold;">{edge_count}</div>
                <div style="font-size: 12px;">关系数量</div>
            </div>
            <div class="stat-box">
                <div style="font-size: 24px; font-weight: bold;">{year_span}</div>
                <div style="font-size: 12px;">时间跨度</div>
            </div>
        </div>
    </div>

    <script>
        var nodes = {nodes_data};
        var edges = {edges_data};
        
        var nodeCount = nodes.length;
        var radius = 25;
        
        var nodeTrace = {{
            x: nodes.map((node, i) => Math.cos(2 * Math.PI * i / nodeCount) * radius),
            y: nodes.map((node, i) => Math.sin(2 * Math.PI * i / nodeCount) * radius),
            mode: 'markers+text',
            type: 'scatter',
            text: nodes.map(node => node.event),
            textposition: 'top center',
            marker: {{
                size: nodes.map(node => node.size || 20),
                color: nodes.map(node => {{
                    var colors = {{
                        'arXiv': '#FF6B6B',
                        'GitHub': '#4ECDC4',
                        'Wikipedia': '#45B7D1',
                        'Description': '#96CEB4'
                    }};
                    return colors[node.source] || '#96CEB4';
                }}),
                line: {{ color: 'white', width: 3 }}
            }},
            hoverinfo: 'text',
            hovertext: nodes.map(node => node.event + ' (' + node.year + ')'),
            customdata: nodes
        }};
        
        var edgeTraces = [];
        edges.forEach(function(edge) {{
            var sourceNode = nodes.find(n => n.id === edge.source);
            var targetNode = nodes.find(n => n.id === edge.target);
            
            if (sourceNode && targetNode) {{
                var sourceIndex = nodes.indexOf(sourceNode);
                var targetIndex = nodes.indexOf(targetNode);
                
                var edgeTrace = {{
                    x: [
                        Math.cos(2 * Math.PI * sourceIndex / nodeCount) * radius,
                        Math.cos(2 * Math.PI * targetIndex / nodeCount) * radius
                    ],
                    y: [
                        Math.sin(2 * Math.PI * sourceIndex / nodeCount) * radius,
                        Math.sin(2 * Math.PI * targetIndex / nodeCount) * radius
                    ],
                    mode: 'lines',
                    type: 'scatter',
                    line: {{ color: '#888', width: 2 }},
                    hoverinfo: 'text',
                    hovertext: edge.relation,
                    showlegend: false
                }};
                
                edgeTraces.push(edgeTrace);
            }}
        }});
        
        var allTraces = [...edgeTraces, nodeTrace];
        
        var layout = {{
            title: '{title} 知识图谱',
            showlegend: false,
            hovermode: 'closest',
            height: 700,
            margin: {{l: 50, r: 50, t: 50, b: 50}},
            xaxis: {{showgrid: false, zeroline: false, showticklabels: false}},
            yaxis: {{showgrid: false, zeroline: false, showticklabels: false}}
        }};
        
        Plotly.newPlot('graph', allTraces, layout);
        
        document.getElementById('graph').on('plotly_click', function(data) {{
            if (data.points[0].curveNumber === edgeTraces.length) {{
                var node = data.points[0].customdata;
                
                var infoDiv = document.getElementById('node-info');
                infoDiv.innerHTML = '<h2>' + node.event + ' (' + node.year + ')</h2>' +
                                   '<p><strong>描述:</strong> ' + (node.description || '无') + '</p>' +
                                   '<p><strong>来源:</strong> ' + (node.source || '未知') + '</p>' +
                                   '<p><strong>人物:</strong> ' + (node.person || '未知') + '</p>';
                infoDiv.classList.add('active');
            }}
        }});
    </script>
</body>
</html>
""".format(
        title=data['metadata']['topic'],
        nodes_data=nodes_data,
        edges_data=edges_data,
        node_count=len(data['nodes']),
        edge_count=len(data['edges']),
        year_span=data['nodes'][-1]['year'] - data['nodes'][0]['year']
    )
    
    return html_template


def main():
    # 加载AI发展史数据
    sample_file = Path("data/samples/ai_development_example.json")
    with open(sample_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"📊 生成酷炫可视化: {data['metadata']['topic']}")
    print(f"   节点数量: {len(data['nodes'])}")
    print(f"   边数量: {len(data['edges'])}")
    
    # 生成时间轴
    timeline_html = create_cool_timeline(data)
    with open("data/outputs/cool_timeline.html", 'w', encoding='utf-8') as f:
        f.write(timeline_html)
    
    # 生成知识图谱
    graph_html = create_cool_graph(data)
    with open("data/outputs/cool_graph.html", 'w', encoding='utf-8') as f:
        f.write(graph_html)
    
    print(f"\n✅ 酷炫可视化生成完成！")
    print(f"   时间轴: data/outputs/cool_timeline.html")
    print(f"   知识图谱: data/outputs/cool_graph.html")
    
    # 打开文件
    import subprocess
    subprocess.run(['open', 'data/outputs/cool_timeline.html'])
    subprocess.run(['open', 'data/outputs/cool_graph.html'])


if __name__ == "__main__":
    main()