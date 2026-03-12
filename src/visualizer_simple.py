"""
简化版可视化模块
"""

import json
from typing import List, Dict, Any


class Visualizer:
    def __init__(self):
        self.colors = {
            'arXiv': '#FF6B6B',
            'GitHub': '#4ECDC4',
            'Wikipedia': '#45B7D1',
            'Description': '#96CEB4'
        }
    
    def create_timeline(self, timeline: List[Dict[str, Any]], topic: str) -> str:
        """创建交互式时间轴"""
        
        timeline_json = json.dumps(timeline, ensure_ascii=False)
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>{topic} - 时间轴</title>
    <meta charset="UTF-8">
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        body {{ font-family: Arial; margin: 20px; background: #f5f5f5; }}
        .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 20px; }}
        h1 {{ color: #333; text-align: center; }}
        #timeline {{ width: 100%; height: 400px; }}
        .event-info {{ margin-top: 20px; padding: 15px; background: #f9f9f9; border-radius: 5px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>{topic} - 发展时间轴</h1>
        <div id="timeline"></div>
        <div id="event-info" class="event-info"></div>
    </div>

    <script>
        var timelineData = {timeline_json};
        
        var years = timelineData.map(d => d.year);
        var events = timelineData.map(d => d.event);
        
        var data = [{{
            x: years,
            y: events,
            mode: 'markers+text',
            type: 'scatter',
            text: events,
            textposition: 'top center',
            marker: {{ size: 12, color: '#4ECDC4' }},
            hoverinfo: 'text',
            hovertext: timelineData.map(d => d.year + ': ' + d.event)
        }}];
        
        var layout = {{
            title: '{topic} 发展时间轴',
            xaxis: {{ title: '年份' }},
            yaxis: {{ title: '事件' }},
            height: 400,
            margin: {{l: 100, r: 50, t: 50, b: 50}}
        }};
        
        Plotly.newPlot('timeline', data, layout);
        
        document.getElementById('timeline').on('plotly_click', function(data) {{
            var point = data.points[0];
            var event = timelineData[point.pointNumber];
            
            var infoDiv = document.getElementById('event-info');
            infoDiv.innerHTML = '<h3>' + event.year + ' - ' + event.event + '</h3>' +
                               '<p><strong>描述:</strong> ' + (event.description || '无') + '</p>';
        }});
    </script>
</body>
</html>
"""
        
        return html
    
    def create_knowledge_graph(self, nodes: List[Dict[str, Any]], 
                             edges: List[Dict[str, Any]], topic: str) -> str:
        """创建交互式知识图谱"""
        
        nodes_json = json.dumps(nodes, ensure_ascii=False)
        edges_json = json.dumps(edges, ensure_ascii=False)
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>{topic} - 知识图谱</title>
    <meta charset="UTF-8">
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        body {{ font-family: Arial; margin: 20px; background: #f5f5f5; }}
        .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 20px; }}
        h1 {{ color: #333; text-align: center; }}
        #graph {{ width: 100%; height: 600px; }}
        .node-info {{ margin-top: 20px; padding: 15px; background: #f9f9f9; border-radius: 5px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>{topic} - 知识图谱</h1>
        <div id="graph"></div>
        <div id="node-info" class="node-info"></div>
    </div>

    <script>
        var nodes = {nodes_json};
        var edges = {edges_json};
        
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
            title: '{topic} 知识图谱',
            showlegend: false,
            hovermode: 'closest',
            height: 600,
            margin: {{l: 50, r: 50, t: 50, b: 50}},
            xaxis: {{showgrid: false, zeroline: false, showticklabels: false}},
            yaxis: {{showgrid: false, zeroline: false, showticklabels: false}}
        }};
        
        Plotly.newPlot('graph', allTraces, layout);
        
        document.getElementById('graph').on('plotly_click', function(data) {{
            if (data.points[0].curveNumber === edgeTraces.length) {{
                var node = data.points[0].customdata;
                
                var infoDiv = document.getElementById('node-info');
                infoDiv.innerHTML = '<h3>' + node.event + ' (' + node.year + ')</h3>' +
                                   '<p><strong>描述:</strong> ' + (node.description || '无') + '</p>' +
                                   '<p><strong>来源:</strong> ' + (node.source || '未知') + '</p>' +
                                   '<p><strong>人物:</strong> ' + (node.person || '未知') + '</p>';
            }}
        }});
    </script>
</body>
</html>
"""
        
        return html


if __name__ == "__main__":
    # 测试
    visualizer = Visualizer()
    
    timeline = [
        {'year': 2014, 'event': 'GANs提出', 'description': 'Ian Goodfellow提出生成对抗网络'},
        {'year': 2016, 'event': 'DCGAN关键突破', 'description': 'Radford等人提出DCGAN'}
    ]
    
    nodes = [
        {'id': 1, 'year': 2014, 'event': 'GANs提出', 'source': 'arXiv', 'size': 30},
        {'id': 2, 'year': 2016, 'event': 'DCGAN关键突破', 'source': 'arXiv', 'size': 25}
    ]
    
    edges = [
        {'source': 1, 'target': 2, 'relation': '后续发展'}
    ]
    
    timeline_html = visualizer.create_timeline(timeline, "GANs")
    graph_html = visualizer.create_knowledge_graph(nodes, edges, "GANs")
    
    print("时间轴HTML长度:", len(timeline_html))
    print("知识图谱HTML长度:", len(graph_html))