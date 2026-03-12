"""
可视化模块
生成交互式时间轴和知识图谱
"""

import json
from typing import List, Dict, Any
from datetime import datetime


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
        
        timeline_html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>{topic} - 时间轴</title>
    <meta charset="UTF-8">
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #333;
            text-align: center;
            margin-bottom: 30px;
        }}
        #timeline {{
            width: 100%;
            height: 400px;
        }}
        .event-info {{
            margin-top: 20px;
            padding: 15px;
            background: #f9f9f9;
            border-radius: 5px;
            display: none;
        }}
        .event-info.active {{
            display: block;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>{topic} - 发展时间轴</h1>
        <div id="timeline"></div>
        <div id="event-info" class="event-info"></div>
    </div>

    <script>
        var timelineData = {json.dumps(timeline, ensure_ascii=False)};
        
        // 创建时间轴数据
        var years = timelineData.map(d => d.year);
        var events = timelineData.map(d => d.event);
        var descriptions = timelineData.map(d => d.description || '');
        var sources = timelineData.map(d => d.source || 'Unknown');
        
        // 创建Plotly时间轴
        var data = {{
            x: years,
            y: events,
            mode: 'markers+text',
            type: 'scatter',
            text: events,
            textposition: 'top center',
            marker: {{
                size: 12,
                color: years.map((year, i) => {
                    var colors = {
                        'arXiv': '#FF6B6B',
                        'GitHub': '#4ECDC4',
                        'Wikipedia': '#45B7D1',
                        'Description': '#96CEB4'
                    };
                    return colors[sources[i]] || '#96CEB4';
                })
            }},
            hoverinfo: 'text',
            hovertext: timelineData.map(d => 
                `<b>${d.year}</b><br>${d.event}<br>${(d.description || '').substring(0, 100)}...`
            )
        }};
        
        var layout = {{
            title: '{topic} 发展时间轴',
            xaxis: {{
                title: '年份',
                tickmode: 'linear',
                dtick: 1
            }},
            yaxis: {{
                title: '事件',
                showgrid: false
            }},
            hovermode: 'closest',
            height: 400,
            margin: {{l: 100, r: 50, t: 50, b: 50}}
        }};
        
        Plotly.newPlot('timeline', [data], layout);
        
        // 点击事件
        document.getElementById('timeline').on('plotly_click', function(data) {{
            var point = data.points[0];
            var event = timelineData[point.pointNumber];
            
            var infoDiv = document.getElementById('event-info');
            infoDiv.innerHTML = `
                <h3>${{event.year}} - ${{event.event}}}</h3>
                <p><strong>描述:</strong> ${{event.description || '无'}}</p>
                <p><strong>来源:</strong> ${{event.source || '未知'}}</p>
                <p><strong>人物:</strong> ${{event.person || '未知'}}</p>
                ${{event.link ? `<p><strong>链接:</strong> <a href="${{event.link}}" target="_blank">${{event.link}}</a></p>` : ''}}
            `;
            infoDiv.classList.add('active');
        }});
    </script>
</body>
</html>
"""
        
        return timeline_html
    
    def create_knowledge_graph(self, nodes: List[Dict[str, Any]], 
                             edges: List[Dict[str, Any]], topic: str) -> str:
        """创建交互式知识图谱"""
        
        # 准备节点数据
        node_ids = [node['id'] for node in nodes]
        node_labels = [node['event'] for node in nodes]
        node_years = [node['year'] for node in nodes]
        node_sources = [node.get('source', 'Unknown') for node in nodes]
        node_sizes = [node.get('size', 20) for node in nodes]
        
        # 准备边数据
        edge_sources = [edge['source'] for edge in edges]
        edge_targets = [edge['target'] for edge in edges]
        edge_labels = [edge['relation'] for edge in edges]
        
        graph_html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>{topic} - 知识图谱</title>
    <meta charset="UTF-8">
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #333;
            text-align: center;
            margin-bottom: 30px;
        }}
        #graph {{
            width: 100%;
            height: 600px;
        }}
        .node-info {{
            margin-top: 20px;
            padding: 15px;
            background: #f9f9f9;
            border-radius: 5px;
            display: none;
        }}
        .node-info.active {{
            display: block;
        }}
        .legend {{
            margin-top: 20px;
            padding: 10px;
            background: #f0f0f0;
            border-radius: 5px;
        }}
        .legend-item {{
            display: inline-block;
            margin-right: 20px;
        }}
        .legend-color {{
            display: inline-block;
            width: 20px;
            height: 20px;
            margin-right: 5px;
            vertical-align: middle;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>{topic} - 知识图谱</h1>
        <div id="graph"></div>
        <div id="node-info" class="node-info"></div>
        <div class="legend">
            <div class="legend-item">
                <span class="legend-color" style="background: #FF6B6B;"></span>
                <span>arXiv</span>
            </div>
            <div class="legend-item">
                <span class="legend-color" style="background: #4ECDC4;"></span>
                <span>GitHub</span>
            </div>
            <div class="legend-item">
                <span class="legend-color" style="background: #45B7D1;"></span>
                <span>Wikipedia</span>
            </div>
            <div class="legend-item">
                <span class="legend-color" style="background: #96CEB4;"></span>
                <span>其他</span>
            </div>
        </div>
    </div>

    <script>
        var nodes = {json.dumps(nodes, ensure_ascii=False)};
        var edges = {json.dumps(edges, ensure_ascii=False)};
        
        // 创建节点轨迹
        var nodeTrace = {{
            x: nodes.map((node, i) => Math.cos(2 * Math.PI * i / nodes.length) * 10),
            y: nodes.map((node, i) => Math.sin(2 * Math.PI * i / nodes.length) * 10),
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
                line: {{
                    color: '#333',
                    width: 2
                }}
            }},
            hoverinfo: 'text',
            hovertext: nodes.map(node => 
                `<b>${{node.event}}</b><br>年份: ${{node.year}}<br>来源: ${{node.source}}`
            ),
            customdata: nodes
        }};
        
        // 创建边轨迹
        var edgeTraces = [];
        edges.forEach(function(edge) {{
            var sourceNode = nodes.find(n => n.id === edge.source);
            var targetNode = nodes.find(n => n.id === edge.target);
            
            if (sourceNode && targetNode) {{
                var sourceIndex = nodes.indexOf(sourceNode);
                var targetIndex = nodes.indexOf(targetNode);
                
                var edgeTrace = {{
                    x: [
                        Math.cos(2 * Math.PI * sourceIndex / nodes.length) * 10,
                        Math.cos(2 * Math.PI * targetIndex / nodes.length) * 10
                    ],
                    y: [
                        Math.sin(2 * Math.PI * sourceIndex / nodes.length) * 10,
                        Math.sin(2 * Math.PI * targetIndex / nodes.length) * 10
                    ],
                    mode: 'lines',
                    type: 'scatter',
                    line: {{
                        color: '#ccc',
                        width: 2
                    }},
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
        
        // 点击事件
        document.getElementById('graph').on('plotly_click', function(data) {{
            if (data.points[0].curveNumber === edgeTraces.length) {{
                // 点击的是节点
                var node = data.points[0].customdata;
                
                var infoDiv = document.getElementById('node-info');
                infoDiv.innerHTML = `
                    <h3>${{node.event}} (${{node.year}})</h3>
                    <p><strong>描述:</strong> ${{node.description || '无'}}</p>
                    <p><strong>来源:</strong> ${{node.source || '未知'}}</p>
                    <p><strong>人物:</strong> ${{node.person || '未知'}}</p>
                    ${{node.link ? `<p><strong>链接:</strong> <a href="${{node.link}}" target="_blank">${{node.link}}</a></p>` : ''}}
                `;
                infoDiv.classList.add('active');
            }}
        }});
    </script>
</body>
</html>
"""
        
        return graph_html
    
    def create_combined_visualization(self, timeline: List[Dict], nodes: List[Dict], 
                                    edges: List[Dict], topic: str) -> str:
        """创建综合可视化页面"""
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>{topic} - 综合可视化</title>
    <meta charset="UTF-8">
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .header {{
            text-align: center;
            margin-bottom: 30px;
        }}
        .header h1 {{
            color: #333;
            margin-bottom: 10px;
        }}
        .header p {{
            color: #666;
        }}
        .visualization-container {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-bottom: 20px;
        }}
        .viz-box {{
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}
        .viz-box h2 {{
            margin-top: 0;
            color: #333;
            font-size: 18px;
        }}
        .viz-box > div {{
            height: 400px;
        }}
        .info-panel {{
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            margin-top: 20px;
        }}
        .info-panel h3 {{
            margin-top: 0;
            color: #333;
        }}
        .stats {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 15px;
            margin-top: 15px;
        }}
        .stat-box {{
            background: #f9f9f9;
            padding: 15px;
            border-radius: 5px;
            text-align: center;
        }}
        .stat-value {{
            font-size: 24px;
            font-weight: bold;
            color: #4ECDC4;
        }}
        .stat-label {{
            font-size: 12px;
            color: #666;
            margin-top: 5px;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>{topic} - 课题历史可视化</h1>
        <p>交互式知识图谱与时间轴</p>
    </div>
    
    <div class="visualization-container">
        <div class="viz-box">
            <h2>时间轴</h2>
            <div id="timeline"></div>
        </div>
        <div class="viz-box">
            <h2>知识图谱</h2>
            <div id="graph"></div>
        </div>
    </div>
    
    <div class="info-panel">
        <h3>统计信息</h3>
        <div class="stats">
            <div class="stat-box">
                <div class="stat-value">{len(nodes)}</div>
                <div class="stat-label">节点数量</div>
            </div>
            <div class="stat-box">
                <div class="stat-value">{len(edges)}</div>
                <div class="stat-label">边数量</div>
            </div>
            <div class="stat-box">
                <div class="stat-value">{len(timeline)}</div>
                <div class="stat-label">事件数量</div>
            </div>
            <div class="stat-box">
                <div class="stat-value">{max([n['year'] for n in nodes]) - min([n['year'] for n in nodes]) if nodes else 0}</div>
                <div class="stat-label">时间跨度(年)</div>
            </div>
        </div>
    </div>

    <script>
        // 这里可以添加时间轴和知识图谱的JavaScript代码
        // 为了简洁，这里省略了具体实现
        console.log('综合可视化页面已加载');
    </script>
</body>
</html>
"""
        
        return html


if __name__ == "__main__":
    # 测试
    visualizer = Visualizer()
    
    # 模拟数据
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
    
    # 生成HTML
    timeline_html = visualizer.create_timeline(timeline, "GANs")
    graph_html = visualizer.create_knowledge_graph(nodes, edges, "GANs")
    
    print("时间轴HTML长度:", len(timeline_html))
    print("知识图谱HTML长度:", len(graph_html))