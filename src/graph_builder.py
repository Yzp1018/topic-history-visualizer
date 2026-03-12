"""
图谱构建模块
构建事件节点和关系边
"""

import json
from typing import List, Dict, Any
from datetime import datetime


class GraphBuilder:
    def __init__(self):
        self.node_id_counter = 1
    
    def build_graph(self, events: List[Dict[str, Any]]) -> tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
        """构建知识图谱"""
        nodes = []
        edges = []
        
        # 构建节点
        for event in events:
            node = {
                'id': event.get('id', self.node_id_counter),
                'year': event.get('year', datetime.now().year),
                'event': event.get('title', ''),
                'description': event.get('description', ''),
                'person': event.get('person', 'Unknown'),
                'source': event.get('source', 'Unknown'),
                'link': event.get('link', ''),
                'size': self._calculate_node_size(event)
            }
            nodes.append(node)
            self.node_id_counter += 1
        
        # 构建边（基于时间顺序和内容相似度）
        edges = self._build_edges(nodes)
        
        return nodes, edges
    
    def _calculate_node_size(self, event: Dict[str, Any]) -> int:
        """计算节点大小（基于重要性）"""
        base_size = 20
        
        # 基于来源的重要性
        source_importance = {
            'arXiv': 30,
            'Wikipedia': 25,
            'GitHub': 20,
            'Description': 15
        }
        
        importance = source_importance.get(event.get('source', 'Unknown'), 15)
        
        # 基于描述长度
        desc_length = len(event.get('description', ''))
        desc_bonus = min(desc_length // 100, 10)
        
        return base_size + importance + desc_bonus
    
    def _build_edges(self, nodes: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """构建边关系"""
        edges = []
        
        # 按年份排序
        sorted_nodes = sorted(nodes, key=lambda x: x['year'])
        
        for i in range(len(sorted_nodes) - 1):
            node1 = sorted_nodes[i]
            node2 = sorted_nodes[i + 1]
            
            # 计算年份间隔
            year_diff = node2['year'] - node1['year']
            
            # 确定关系类型
            if year_diff <= 1:
                relation = "直接后续"
            elif year_diff <= 3:
                relation = "后续发展"
            elif year_diff <= 5:
                relation = "中期影响"
            else:
                relation = "长期影响"
            
            edges.append({
                'source': node1['id'],
                'target': node2['id'],
                'relation': relation,
                'year_diff': year_diff
            })
        
        # 添加内容相似度关系（简化版）
        for i in range(len(sorted_nodes)):
            for j in range(i + 1, len(sorted_nodes)):
                node1 = sorted_nodes[i]
                node2 = sorted_nodes[j]
                
                # 如果有共同的关键词，添加关联
                if self._have_common_keywords(node1, node2):
                    edges.append({
                        'source': node1['id'],
                        'target': node2['id'],
                        'relation': '相关',
                        'year_diff': node2['year'] - node1['year']
                    })
        
        return edges
    
    def _have_common_keywords(self, node1: Dict, node2: Dict) -> bool:
        """检查两个节点是否有共同关键词"""
        # 简化的关键词检查
        text1 = (node1.get('event', '') + ' ' + node1.get('description', '')).lower()
        text2 = (node2.get('event', '') + ' ' + node2.get('description', '')).lower()
        
        # 提取简单关键词
        keywords1 = set(text1.split())
        keywords2 = set(text2.split())
        
        common = keywords1.intersection(keywords2)
        
        # 如果有3个以上共同词，认为相关
        return len(common) > 3
    
    def build_timeline(self, events: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """构建时间轴"""
        timeline = []
        
        for event in events:
            timeline.append({
                'year': event.get('year', datetime.now().year),
                'event': event.get('title', ''),
                'description': event.get('description', ''),
                'person': event.get('person', 'Unknown'),
                'source': event.get('source', 'Unknown'),
                'link': event.get('link', '')
            })
        
        # 按年份排序
        timeline.sort(key=lambda x: x['year'])
        
        return timeline
    
    def export_json(self, nodes: List[Dict], edges: List[Dict], 
                   timeline: List[Dict], output_path: str):
        """导出JSON文件"""
        data = {
            'metadata': {
                'created_at': datetime.now().isoformat(),
                'node_count': len(nodes),
                'edge_count': len(edges),
                'timeline_count': len(timeline)
            },
            'nodes': nodes,
            'edges': edges,
            'timeline': timeline
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def get_graph_statistics(self, nodes: List[Dict], edges: List[Dict]) -> Dict[str, Any]:
        """获取图谱统计信息"""
        if not nodes:
            return {}
        
        years = [node['year'] for node in nodes]
        
        return {
            'total_nodes': len(nodes),
            'total_edges': len(edges),
            'min_year': min(years),
            'max_year': max(years),
            'year_span': max(years) - min(years) if years else 0,
            'avg_degree': len(edges) * 2 / len(nodes) if nodes else 0
        }


if __name__ == "__main__":
    # 测试
    builder = GraphBuilder()
    
    # 模拟事件数据
    events = [
        {
            'id': 1,
            'year': 2014,
            'title': 'GANs提出',
            'description': 'Ian Goodfellow提出生成对抗网络',
            'person': 'Ian Goodfellow',
            'source': 'arXiv',
            'link': 'https://arxiv.org/abs/1406.2661'
        },
        {
            'id': 2,
            'year': 2016,
            'title': 'DCGAN关键突破',
            'description': 'Radford等人提出DCGAN',
            'person': 'Radford et al.',
            'source': 'arXiv',
            'link': 'https://arxiv.org/abs/1511.06434'
        }
    ]
    
    nodes, edges = builder.build_graph(events)
    timeline = builder.build_timeline(events)
    
    print(f"节点数量: {len(nodes)}")
    print(f"边数量: {len(edges)}")
    print(f"时间轴事件: {len(timeline)}")
    
    # 打印节点
    print("\n节点:")
    for node in nodes:
        print(f"  {node['year']}: {node['event']}")
    
    # 打印边
    print("\n边:")
    for edge in edges:
        print(f"  {edge['source']} -> {edge['target']}: {edge['relation']}")