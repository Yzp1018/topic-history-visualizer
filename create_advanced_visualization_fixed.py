#!/usr/bin/env python3
"""
创建更酷炫的知识图谱可视化 - 修正版
"""

import json
from pathlib import Path

def create_advanced_timeline(data):
    """创建高级时间轴"""
    timeline_html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>{data['metadata']['topic']} - 高级时间轴</title>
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
            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        }}
        #timeline {{
            width: 100%;
            height: 500px;
            border-radius: 10px;
        }}
        .event-info {{
            margin-top: 20px;
            padding: 20px;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            border-radius: 10px;
            display: none;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        .event-info.active {{
            display: block;
            animation: fadeIn 0.5s;
        }}
        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(-10px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        .stats {{
            display: flex;
            justify-content: space-around;
            margin-top: 20px;
            flex-wrap: wrap;
        }}
        .stat-box {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px 25px;
            border-radius: 10px;
            margin: 10px;
            text-align: center;
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }}
        .stat-value {{
            font-size: 24px;
            font-weight: bold;
        }}
        .stat-label {{
            font-size: 12px;
            opacity: 0.8;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 {data['metadata']['topic']} - 高级时间轴</h1>
        <div id="timeline"></div>
        <div id="event-info" class="event-info"></div>
        <div class="stats">
            <div class="stat-box">
                <div class="stat-value">{len(data['nodes'])}</div>
                <div class="stat-label">节点数量</div>
            </div>
            <div class="stat-box">
                <div class="stat-value">{len(data['edges'])}</div>
                <div class="stat-label">关系数量</div>
            </div>
            <div class="stat-box">
                <div class="stat-value">{data['nodes'][-1]['year'] - data['nodes'][0]['year']}</div>
                <div class="stat-label">时间跨度(年)</div>
            </div>
            <div class="stat-box">
                <div class="stat-value">{len(data['timeline'])}</div>
                <div class="stat-label">关键事件</div>
            </div>
        </div>
    </div>

    <script>
        var timelineData = {json.dumps(data['timeline'], ensure_ascii=False)};
        
        // 创建时间轴数据
        var years = timelineData.map(d => d.year);
        var events = timelineData.map(d => d.event);
        var descriptions = timelineData.map(d => d.description || '');
        
        // 创建颜色渐变
        var colors = years.map((year, i) => {{
            var ratio = i / years.length;
            var r = Math.floor(102 + ratio * 153);
            var g = Math.floor(126 + ratio * 50);
            var b = Math.floor(234 - ratio * 100);
            return `rgb(${{r}},${{g}},${{b}})`;
        }});
        
        // 创建Plotly时间轴
        var data = [{{
            x: years,
            y: events,
            mode: 'markers+text',
            type: 'scatter',
            text: events,
            textposition: 'top center',
            marker: {{
                size: years.map((year, i) => 15 + (i / years.length) * 10),
                color: colors,
                line: {{
                    color: 'white',
                    width: 2
                }},
                symbol: 'circle'
            }},
            hoverinfo: 'text',
            hovertext: timelineData.map(d => 
                `<b>${{d.year}}</b><br>${{d.event}}<br>${{(d.description || '').substring(0, 100)}}...`
            )
        }}];
        
        var layout = {{
            title: {{
                text: '{data['metadata']['topic']} 发展时间轴',
                font: {{ size: 24 }}
            }},
            xaxis: {{
                title: '年份',
                tickmode: 'linear',
                dtick: 5,
                gridcolor: '#ddd'
            }},
            yaxis: {{
                title: '事件',
                showgrid: false
            }},
            hovermode: 'closest',
            height: 500,
            margin: {{l: 150, r: 50, t: 80, b: 50}},
            plot_bgcolor: '#f9f9f9',
            paper_bgcolor: 'white'
        }};
        
        Plotly.newPlot('timeline', data, layout);
        
        // 点击事件
        document.getElementById('timeline').on('plotly_click', function(data) {{
            var point = data.points[0];
            var event = timelineData[point.pointNumber];
            
            var infoDiv = document.getElementById('event-info');
            infoDiv.innerHTML = `
                <h2>${{event.year}} - ${{event.event}}}</h2>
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


def create_advanced_graph(data):
    """创建高级知识图谱"""
    graph_html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>{data['metadata']['topic']} - 高级知识图谱</title>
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
            text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        }}
        #graph {{
            width: 100%;
            height: 700px;
            border-radius: 10px;
        }}
        .node-info {{
            margin-top: 20px;
            padding: 20px;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            border-radius: 10px;
            display: none;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        .node-info.active {{
            display: block;
            animation: fadeIn 0.5s;
        }}
        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(-10px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
        .legend {{
            margin-top: 20px;
            padding: 15px;
            background: #f0f0f0;
            border-radius: 10px;
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
        }}
        .legend-item {{
            display: flex;
            align-items: center;
            margin: 5px 15px;
        }}
        .legend-color {{
            width: 20px;
            height: 20px;
            border-radius: 50%;
            margin-right: 8px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.2);
        }}
        .stats {{
            display: flex;
            justify-content: space-around;
            margin-top: 20px;
            flex-wrap: wrap;
        }}
        .stat-box {{
            background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
            color: white;
            padding: 15px 25px;
            border-radius: 10px;
            margin: 10px;
            text-align: center;
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }}
        .stat-value {{
            font-size: 24px;
            font-weight: bold;
        }}
        .stat-label {{
            font-size: 12px;
            opacity: 0.8;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🕸️ {data['metadata']['topic']} - 高级知识图谱</h1>
        <div id="graph"></div>
        <div id="node-info" class="node-info"></div>
        <div class="legend">
            <div class="legend-item">
                <div class="legend-color" style="background: #FF6B6B;"></div>
                <span>arXiv</span>
            </div>
            <div class="legend-item">
                <div class="legend-color" style="background: #4ECDC4;"></div>
                <span>GitHub</span>
            </div>
            <div class="legend-item">
                <div class="legend-color" style="background: #45B7D1;"></div>
                <span>Wikipedia</span>
            </div>
            <div class="legend-item">
                <div class="legend-color" style="background: #96CEB4;"></div>
                <span>其他</span>
            </div>
        </div>
        <div class="stats">
            <div class="stat-box">
                <div class="stat-value">{len(data['nodes'])}</div>
                <div class="stat-label">节点数量</div>
            </div>
            <div class="stat-box">
                <div class="stat-value">{len(data['edges'])}</div>
                <div class="stat-label">关系数量</div>
            </div>
            <div class="stat-box">
                <div class="stat-value">{data['nodes'][-1]['year'] - data['nodes'][0]['year']}</div>
                <div class="stat-label">时间跨度(年)</div>
            </div>
            <div class="stat-box">
                <div class="stat-value">{len(set([n['source'] for n in data['nodes']]))}</div>
                <div class="stat-label">数据源数量</div>
            </div>
        </div>
    </div>

    <script>
        var nodes = {json.dumps(data['nodes'], ensure_ascii=False)};
        var edges = {json.dumps(data['edges'], ensure_ascii=False)};
        
        // 计算节点位置（圆形布局）
        var nodeCount = nodes.length;
        var radius = 25;
        
        // 创建节点轨迹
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
                line: {{
                    color: 'white',
                    width: 3
                }},
                symbol: 'circle'
            }},
            hoverinfo: 'text',
            hovertext: nodes.map(node => 
                `<b>${{node.event}}</b><br>年份: ${{node.year}}<br>来源: ${{node.source}}<br>人物: ${{node.person}}`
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
                        Math.cos(2 * Math.PI * sourceIndex / nodeCount) * radius,
                        Math.cos(2 * Math.PI * targetIndex / nodeCount) * radius
                    ],
                    y: [
                        Math.sin(2 * Math.PI * sourceIndex / nodeCount) * radius,
                        Math.sin(2 * Math.PI * targetIndex / nodeCount) * radius
                    ],
                    mode: 'lines',
                    type: 'scatter',
                    line: {{
                        color: '#888',
                        width: 2,
                        dash: 'solid'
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
            title: {{
                text: '{data['metadata']['topic']} 知识图谱',
                font: {{ size: 24 }}
            }},
            showlegend: false,
            hovermode: 'closest',
            height: 700,
            margin: {{l: 50, r: 50, t: 80, b: 50}},
            xaxis: {{showgrid: false, zeroline: false, showticklabels: false}},
            yaxis: {{showgrid: false, zeroline: false, showticklabels: false}},
            plot_bgcolor: '#f9f9f9',
            paper_bgcolor: 'white'
        }};
        
        Plotly.newPlot('graph', allTraces, layout);
        
        // 点击事件
        document.getElementById('graph').on('plotly_click', function(data) {{
            if (data.points[0].curveNumber === edgeTraces.length) {{
                // 点击的是节点
                var node = data.points[0].customdata;
                
                var infoDiv = document.getElementById('node-info');
                infoDiv.innerHTML = `
                    <h2>${{node.event}} (${{node.year}})</h2>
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


def main():
    # 加载AI发展史数据
    sample_file = Path("data/samples/ai_development_example.json")
    with open(sample_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"📊 生成高级可视化: {data['metadata']['topic']}")
    print(f"   节点数量: {len(data['nodes'])}")
    print(f"   边数量: {len(data['edges'])}")
    
    # 生成高级时间轴
    timeline_html = create_advanced_timeline(data)
    with open("data/outputs/advanced_timeline.html", 'w', encoding='utf-8') as f:
        f.write(timeline_html)
    
    # 生成高级知识图谱
    graph_html = create_advanced_graph(data)
    with open("data/outputs/advanced_graph.html", 'w', encoding='utf-8') as f:
        f.write(graph_html)
    
    print(f"\n✅ 高级可视化生成完成！")
    print(f"   时间轴: data/outputs/advanced_timeline.html")
    print(f"   知识图谱: data/outputs/advanced_graph.html")
    
    # 打开文件
    import subprocess
    subprocess.run(['open', 'data/outputs/advanced_timeline.html'])
    subprocess.run(['open', 'data/outputs/advanced_graph.html'])


if __name__ == "__main__":
    main()