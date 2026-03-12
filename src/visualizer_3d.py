"""
3D可视化模块
支持3D动态知识图谱和鼠标拖动交互
"""

import json
from typing import List, Dict, Any


class Visualizer3D:
    def __init__(self):
        self.colors = {
            'arXiv': '#FF6B6B',
            'GitHub': '#4ECDC4',
            'Wikipedia': '#45B7D1',
            'Description': '#96CEB4',
            'Generated': '#FFD93D'
        }
    
    def create_3d_timeline(self, timeline: List[Dict[str, Any]], topic: str) -> str:
        """创建3D时间轴"""
        
        timeline_json = json.dumps(timeline, ensure_ascii=False)
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>{topic} - 3D时间轴</title>
    <meta charset="UTF-8">
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        body {{ 
            font-family: 'Arial', sans-serif; 
            margin: 0; 
            padding: 20px; 
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            min-height: 100vh;
        }}
        .container {{ 
            max-width: 1400px; 
            margin: 0 auto; 
            background: rgba(255,255,255,0.05); 
            border-radius: 20px; 
            padding: 30px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.5);
        }}
        h1 {{ 
            color: #fff; 
            text-align: center; 
            margin-bottom: 30px;
            font-size: 2.5em;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
        }}
        #timeline3d {{ 
            width: 100%; 
            height: 600px; 
            border-radius: 10px;
        }}
        .controls {{
            margin-top: 20px;
            text-align: center;
            color: #fff;
        }}
        .control-btn {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 10px 20px;
            margin: 5px;
            border-radius: 25px;
            cursor: pointer;
            font-size: 14px;
            transition: transform 0.2s;
        }}
        .control-btn:hover {{
            transform: scale(1.05);
        }}
        .info-panel {{
            margin-top: 20px;
            padding: 20px;
            background: rgba(255,255,255,0.1);
            border-radius: 10px;
            color: #fff;
            display: none;
        }}
        .info-panel.active {{
            display: block;
            animation: fadeIn 0.5s;
        }}
        @keyframes fadeIn {{
            from {{ opacity: 0; transform: translateY(-10px); }}
            to {{ opacity: 1; transform: translateY(0); }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 {topic} - 3D时间轴</h1>
        <div id="timeline3d"></div>
        <div class="controls">
            <button class="control-btn" onclick="rotateX()">绕X轴旋转</button>
            <button class="control-btn" onclick="rotateY()">绕Y轴旋转</button>
            <button class="control-btn" onclick="rotateZ()">绕Z轴旋转</button>
            <button class="control-btn" onclick="resetView()">重置视图</button>
            <button class="control-btn" onclick="toggleAnimation()">切换动画</button>
        </div>
        <div id="info-panel" class="info-panel"></div>
    </div>

    <script>
        var timelineData = {timeline_json};
        
        // 创建3D散点图数据
        var years = timelineData.map(d => d.year);
        var events = timelineData.map(d => d.event);
        var descriptions = timelineData.map(d => d.description || '');
        
        // 3D坐标计算
        var x = years.map((year, i) => (year - 1950) / 10);
        var y = timelineData.map((d, i) => Math.sin(i * 0.5) * 10);
        var z = timelineData.map((d, i) => Math.cos(i * 0.5) * 10);
        
        // 颜色渐变
        var colors = years.map((year, i) => {{
            var ratio = i / years.length;
            var r = Math.floor(102 + ratio * 153);
            var g = Math.floor(126 + ratio * 50);
            var b = Math.floor(234 - ratio * 100);
            return `rgb(${{r}},${{g}},${{b}})`;
        }});
        
        var trace = {{
            x: x,
            y: y,
            z: z,
            mode: 'markers+text',
            type: 'scatter3d',
            text: events,
            textposition: 'top center',
            marker: {{
                size: 8,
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
        }};
        
        var layout = {{
            title: {{
                text: '{topic} 3D时间轴',
                font: {{ size: 24, color: 'white' }},
                x: 0.5
            }},
            scene: {{
                xaxis: {{ 
                    title: '年份',
                    gridcolor: 'rgba(255,255,255,0.2)',
                    zerolinecolor: 'rgba(255,255,255,0.5)',
                    color: 'white'
                }},
                yaxis: {{ 
                    title: 'Y轴',
                    gridcolor: 'rgba(255,255,255,0.2)',
                    zerolinecolor: 'rgba(255,255,255,0.5)',
                    color: 'white'
                }},
                zaxis: {{ 
                    title: 'Z轴',
                    gridcolor: 'rgba(255,255,255,0.2)',
                    zerolinecolor: 'rgba(255,255,255,0.5)',
                    color: 'white'
                }},
                camera: {{
                    eye: {{ x: 1.5, y: 1.5, z: 1.5 }}
                }}
            }},
            height: 600,
            margin: {{l: 0, r: 0, t: 50, b: 0}},
            paper_bgcolor: 'rgba(0,0,0,0)',
            plot_bgcolor: 'rgba(0,0,0,0)'
        }};
        
        Plotly.newPlot('timeline3d', [trace], layout);
        
        // 旋转控制
        var rotationAngle = 0;
        var animationEnabled = true;
        
        function rotateX() {{
            Plotly.relayout('timeline3d', {{
                'scene.camera.eye.x': 1.5,
                'scene.camera.eye.y': 1.5,
                'scene.camera.eye.z': 1.5
            }});
        }}
        
        function rotateY() {{
            Plotly.relayout('timeline3d', {{
                'scene.camera.eye.x': 1.5,
                'scene.camera.eye.y': 1.5,
                'scene.camera.eye.z': 1.5
            }});
        }}
        
        function rotateZ() {{
            Plotly.relayout('timeline3d', {{
                'scene.camera.eye.x': 1.5,
                'scene.camera.eye.y': 1.5,
                'scene.camera.eye.z': 1.5
            }});
        }}
        
        function resetView() {{
            Plotly.relayout('timeline3d', {{
                'scene.camera.eye.x': 1.5,
                'scene.camera.eye.y': 1.5,
                'scene.camera.eye.z': 1.5
            }});
        }}
        
        function toggleAnimation() {{
            animationEnabled = !animationEnabled;
            if (animationEnabled) {{
                startAnimation();
            }}
        }}
        
        function startAnimation() {{
            if (!animationEnabled) return;
            
            rotationAngle += 0.01;
            var eyeX = 2 * Math.cos(rotationAngle);
            var eyeY = 2 * Math.sin(rotationAngle);
            var eyeZ = 1.5;
            
            Plotly.relayout('timeline3d', {{
                'scene.camera.eye.x': eyeX,
                'scene.camera.eye.y': eyeY,
                'scene.camera.eye.z': eyeZ
            }});
            
            requestAnimationFrame(startAnimation);
        }}
        
        // 点击事件
        document.getElementById('timeline3d').on('plotly_click', function(data) {{
            var point = data.points[0];
            var event = timelineData[point.pointNumber];
            
            var infoDiv = document.getElementById('info-panel');
            infoDiv.innerHTML = `
                <h2>${{event.year}} - ${{event.event}}}</h2>
                <p><strong>描述:</strong> ${{event.description || '无'}}</p>
            `;
            infoDiv.classList.add('active');
        }});
        
        // 启动自动旋转
        startAnimation();
    </script>
</body>
</html>
"""
        
        return html
    
    def create_3d_knowledge_graph(self, nodes: List[Dict[str, Any]], 
                                 edges: List[Dict[str, Any]], topic: str) -> str:
        """创建3D知识图谱"""
        
        nodes_json = json.dumps(nodes, ensure_ascii=False)
        edges_json = json.dumps(edges, ensure_ascii=False)
        
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>{topic} - 3D知识图谱</title>
    <meta charset="UTF-8">
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        body {{ 
            font-family: 'Arial', sans-serif; 
            margin: 0; 
            padding: 20px; 
            background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
            min-height: 100vh;
        }}
        .container {{ 
            max-width: 1400px; 
            margin: 0 auto; 
            background: rgba(255,255,255,0.05); 
            border-radius: 20px; 
            padding: 30px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.5);
        }}
        h1 {{ 
            color: #fff; 
            text-align: center; 
            margin-bottom: 30px;
            font-size: 2.5em;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
        }}
        #graph3d {{ 
            width: 100%; 
            height: 700px; 
            border-radius: 10px;
        }}
        .controls {{
            margin-top: 20px;
            text-align: center;
            color: #fff;
        }}
        .control-btn {{
            background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
            color: white;
            border: none;
            padding: 10px 20px;
            margin: 5px;
            border-radius: 25px;
            cursor: pointer;
            font-size: 14px;
            transition: transform 0.2s;
        }}
        .control-btn:hover {{
            transform: scale(1.05);
        }}
        .legend {{
            margin-top: 20px;
            padding: 15px;
            background: rgba(255,255,255,0.1);
            border-radius: 10px;
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
        }}
        .legend-item {{
            display: flex;
            align-items: center;
            margin: 5px 15px;
            color: #fff;
        }}
        .legend-color {{
            width: 20px;
            height: 20px;
            border-radius: 50%;
            margin-right: 8px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.3);
        }}
        .node-info {{
            margin-top: 20px;
            padding: 20px;
            background: rgba(255,255,255,0.1);
            border-radius: 10px;
            color: #fff;
            display: none;
        }}
        .node-info.active {{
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
        <h1>🕸️ {topic} - 3D知识图谱</h1>
        <div id="graph3d"></div>
        <div class="controls">
            <button class="control-btn" onclick="rotateX()">绕X轴旋转</button>
            <button class="control-btn" onclick="rotateY()">绕Y轴旋转</button>
            <button class="control-btn" onclick="rotateZ()">绕Z轴旋转</button>
            <button class="control-btn" onclick="resetView()">重置视图</button>
            <button class="control-btn" onclick="toggleAnimation()">切换动画</button>
        </div>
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
                <div class="stat-value">{len(nodes)}</div>
                <div class="stat-label">节点数量</div>
            </div>
            <div class="stat-box">
                <div class="stat-value">{len(edges)}</div>
                <div class="stat-label">关系数量</div>
            </div>
            <div class="stat-box">
                <div class="stat-value">3D</div>
                <div class="stat-label">视图模式</div>
            </div>
        </div>
        <div id="node-info" class="node-info"></div>
    </div>

    <script>
        var nodes = {nodes_json};
        var edges = {edges_json};
        
        // 创建3D节点数据
        var nodeCount = nodes.length;
        var radius = 20;
        
        var x = nodes.map((node, i) => Math.cos(2 * Math.PI * i / nodeCount) * radius);
        var y = nodes.map((node, i) => Math.sin(2 * Math.PI * i / nodeCount) * radius);
        var z = nodes.map((node, i) => (node.year - 1950) / 10);
        
        var nodeTrace = {{
            x: x,
            y: y,
            z: z,
            mode: 'markers+text',
            type: 'scatter3d',
            text: nodes.map(node => node.event),
            textposition: 'top center',
            marker: {{
                size: nodes.map(node => node.size || 10),
                color: nodes.map(node => {{
                    var colors = {{
                        'arXiv': '#FF6B6B',
                        'GitHub': '#4ECDC4',
                        'Wikipedia': '#45B7D1',
                        'Description': '#96CEB4',
                        'Generated': '#FFD93D'
                    }};
                    return colors[node.source] || '#96CEB4';
                }}),
                line: {{
                    color: 'white',
                    width: 2
                }},
                symbol: 'circle'
            }},
            hoverinfo: 'text',
            hovertext: nodes.map(node => node.event + ' (' + node.year + ')'),
            customdata: nodes
        }};
        
        // 创建3D边数据
        var edgeTraces = [];
        edges.forEach(function(edge) {{
            var sourceNode = nodes.find(n => n.id === edge.source);
            var targetNode = nodes.find(n => n.id === edge.target);
            
            if (sourceNode && targetNode) {{
                var sourceIndex = nodes.indexOf(sourceNode);
                var targetIndex = nodes.indexOf(targetNode);
                
                var edgeTrace = {{
                    x: [x[sourceIndex], x[targetIndex]],
                    y: [y[sourceIndex], y[targetIndex]],
                    z: [z[sourceIndex], z[targetIndex]],
                    mode: 'lines',
                    type: 'scatter3d',
                    line: {{
                        color: 'rgba(200,200,200,0.5)',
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
            title: {{
                text: '{topic} 3D知识图谱',
                font: {{ size: 24, color: 'white' }},
                x: 0.5
            }},
            scene: {{
                xaxis: {{ 
                    title: 'X轴',
                    gridcolor: 'rgba(255,255,255,0.2)',
                    zerolinecolor: 'rgba(255,255,255,0.5)',
                    color: 'white'
                }},
                yaxis: {{ 
                    title: 'Y轴',
                    gridcolor: 'rgba(255,255,255,0.2)',
                    zerolinecolor: 'rgba(255,255,255,0.5)',
                    color: 'white'
                }},
                zaxis: {{ 
                    title: '年份',
                    gridcolor: 'rgba(255,255,255,0.2)',
                    zerolinecolor: 'rgba(255,255,255,0.5)',
                    color: 'white'
                }},
                camera: {{
                    eye: {{ x: 1.5, y: 1.5, z: 1.5 }}
                }}
            }},
            height: 700,
            margin: {{l: 0, r: 0, t: 50, b: 0}},
            paper_bgcolor: 'rgba(0,0,0,0)',
            plot_bgcolor: 'rgba(0,0,0,0)'
        }};
        
        Plotly.newPlot('graph3d', allTraces, layout);
        
        // 旋转控制
        var rotationAngle = 0;
        var animationEnabled = true;
        
        function rotateX() {{
            Plotly.relayout('graph3d', {{
                'scene.camera.eye.x': 1.5,
                'scene.camera.eye.y': 1.5,
                'scene.camera.eye.z': 1.5
            }});
        }}
        
        function rotateY() {{
            Plotly.relayout('graph3d', {{
                'scene.camera.eye.x': 1.5,
                'scene.camera.eye.y': 1.5,
                'scene.camera.eye.z': 1.5
            }});
        }}
        
        function rotateZ() {{
            Plotly.relayout('graph3d', {{
                'scene.camera.eye.x': 1.5,
                'scene.camera.eye.y': 1.5,
                'scene.camera.eye.z': 1.5
            }});
        }}
        
        function resetView() {{
            Plotly.relayout('graph3d', {{
                'scene.camera.eye.x': 1.5,
                'scene.camera.eye.y': 1.5,
                'scene.camera.eye.z': 1.5
            }});
        }}
        
        function toggleAnimation() {{
            animationEnabled = !animationEnabled;
            if (animationEnabled) {{
                startAnimation();
            }}
        }}
        
        function startAnimation() {{
            if (!animationEnabled) return;
            
            rotationAngle += 0.01;
            var eyeX = 2 * Math.cos(rotationAngle);
            var eyeY = 2 * Math.sin(rotationAngle);
            var eyeZ = 1.5;
            
            Plotly.relayout('graph3d', {{
                'scene.camera.eye.x': eyeX,
                'scene.camera.eye.y': eyeY,
                'scene.camera.eye.z': eyeZ
            }});
            
            requestAnimationFrame(startAnimation);
        }}
        
        // 点击事件
        document.getElementById('graph3d').on('plotly_click', function(data) {{
            if (data.points[0].curveNumber === edgeTraces.length) {{
                var node = data.points[0].customdata;
                
                var infoDiv = document.getElementById('node-info');
                infoDiv.innerHTML = `
                    <h2>${{node.event}} (${{node.year}})</h2>
                    <p><strong>描述:</strong> ${{node.description || '无'}}</p>
                    <p><strong>来源:</strong> ${{node.source || '未知'}}</p>
                    <p><strong>人物:</strong> ${{node.person || '未知'}}</p>
                `;
                infoDiv.classList.add('active');
            }}
        }});
        
        // 启动自动旋转
        startAnimation();
    </script>
</body>
</html>
"""
        
        return html


if __name__ == "__main__":
    # 测试
    visualizer = Visualizer3D()
    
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
    
    timeline_html = visualizer.create_3d_timeline(timeline, "GANs")
    graph_html = visualizer.create_3d_knowledge_graph(nodes, edges, "GANs")
    
    print("3D时间轴HTML长度:", len(timeline_html))
    print("3D知识图谱HTML长度:", len(graph_html))