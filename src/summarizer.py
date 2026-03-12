"""
总结模块
使用AI总结关键事件和关系
"""

import re
import json
from typing import List, Dict, Any
from datetime import datetime


class EventSummarizer:
    def __init__(self):
        self.event_templates = [
            "提出", "发表", "发布", "创建", "开发", "实现", "突破", "进展",
            "改进", "优化", "应用", "使用", "研究", "分析", "总结"
        ]
    
    def generate_events(self, topic: str, description: str = None, 
                       github_data: List[Dict] = None,
                       arxiv_data: List[Dict] = None,
                       wiki_data: Dict = None,
                       max_events: int = 20) -> List[Dict[str, Any]]:
        """生成事件列表"""
        events = []
        
        # 从维基百科提取事件
        if wiki_data and wiki_data.get('extract'):
            wiki_events = self._extract_events_from_wiki(wiki_data['extract'], topic)
            events.extend(wiki_events)
        
        # 从arXiv论文提取事件
        if arxiv_data:
            arxiv_events = self._extract_events_from_arxiv(arxiv_data)
            events.extend(arxiv_events)
        
        # 从GitHub项目提取事件
        if github_data:
            github_events = self._extract_events_from_github(github_data)
            events.extend(github_events)
        
        # 从描述文本提取事件
        if description:
            desc_events = self._extract_events_from_description(description, topic)
            events.extend(desc_events)
        
        # 去重和排序
        events = self._deduplicate_events(events)
        events = self._sort_events_by_year(events)
        
        # 限制数量
        events = events[:max_events]
        
        # 添加ID
        for i, event in enumerate(events):
            event['id'] = i + 1
        
        return events
    
    def _extract_events_from_wiki(self, text: str, topic: str) -> List[Dict[str, Any]]:
        """从维基百科文本提取事件"""
        events = []
        
        # 匹配年份和事件
        year_pattern = r'(\d{4})[^。！？\n]{10,100}'
        matches = re.findall(year_pattern, text)
        
        for match in matches:
            # 这里简化处理，实际应该更复杂的NLP处理
            year = int(match[:4])
            event_text = match[4:].strip()
            
            if event_text and 1900 <= year <= datetime.now().year:
                events.append({
                    'year': year,
                    'title': event_text[:50],
                    'description': event_text,
                    'source': 'Wikipedia',
                    'person': 'Unknown',
                    'link': ''
                })
        
        return events
    
    def _extract_events_from_arxiv(self, papers: List[Dict]) -> List[Dict[str, Any]]:
        """从arXiv论文提取事件"""
        events = []
        
        for paper in papers:
            # 提取年份
            published = paper.get('published', '')
            year = int(published[:4]) if published else datetime.now().year
            
            # 提取标题和摘要
            title = paper.get('title', '')
            summary = paper.get('summary', '')
            
            events.append({
                'year': year,
                'title': title[:100],
                'description': summary[:200] + '...' if len(summary) > 200 else summary,
                'source': 'arXiv',
                'person': ', '.join(paper.get('authors', [])[:3]),
                'link': paper.get('link', '')
            })
        
        return events
    
    def _extract_events_from_github(self, repos: List[Dict]) -> List[Dict[str, Any]]:
        """从GitHub项目提取事件"""
        events = []
        
        for repo in repos:
            # 提取年份
            created_at = repo.get('created_at', '')
            year = int(created_at[:4]) if created_at else datetime.now().year
            
            events.append({
                'year': year,
                'title': repo.get('name', ''),
                'description': repo.get('description', ''),
                'source': 'GitHub',
                'person': repo.get('full_name', ''),
                'link': repo.get('url', '')
            })
        
        return events
    
    def _extract_events_from_description(self, description: str, topic: str) -> List[Dict[str, Any]]:
        """从描述文本提取事件"""
        events = []
        
        # 匹配年份和事件描述
        patterns = [
            r'(\d{4})[^。！？\n]{5,50}',
            r'(\d{4})年[^。！？\n]{5,50}',
        ]
        
        for pattern in patterns:
            matches = re.findall(pattern, description)
            for match in matches:
                if isinstance(match, tuple):
                    year = int(match[0])
                    event_text = match[1] if len(match) > 1 else ''
                else:
                    year = int(match[:4])
                    event_text = match[4:].strip()
                
                if event_text and 1900 <= year <= datetime.now().year:
                    events.append({
                        'year': year,
                        'title': event_text[:50],
                        'description': event_text,
                        'source': 'Description',
                        'person': 'Unknown',
                        'link': ''
                    })
        
        return events
    
    def _deduplicate_events(self, events: List[Dict]) -> List[Dict]:
        """去重事件"""
        seen = set()
        unique_events = []
        
        for event in events:
            # 创建事件标识符
            event_id = f"{event.get('year', '')}-{event.get('title', '')}"
            
            if event_id not in seen:
                seen.add(event_id)
                unique_events.append(event)
        
        return unique_events
    
    def _sort_events_by_year(self, events: List[Dict]) -> List[Dict]:
        """按年份排序事件"""
        return sorted(events, key=lambda x: x.get('year', 0))
    
    def generate_event_relations(self, events: List[Dict]) -> List[Dict[str, Any]]:
        """生成事件关系"""
        relations = []
        
        # 简单的关系生成逻辑
        for i in range(len(events) - 1):
            event1 = events[i]
            event2 = events[i + 1]
            
            # 基于年份的关系
            year_diff = event2.get('year', 0) - event1.get('year', 0)
            
            if year_diff <= 2:
                relation = "后续发展"
            elif year_diff <= 5:
                relation = "中期发展"
            else:
                relation = "长期影响"
            
            relations.append({
                'source': event1.get('id', i + 1),
                'target': event2.get('id', i + 2),
                'relation': relation
            })
        
        return relations


if __name__ == "__main__":
    # 测试
    summarizer = EventSummarizer()
    
    # 模拟数据
    github_data = [
        {'name': 'GAN', 'description': 'Generative Adversarial Networks', 'created_at': '2014-06-10', 'url': 'https://github.com/goodfeli/gan'},
        {'name': 'DCGAN', 'description': 'Deep Convolutional GAN', 'created_at': '2015-11-19', 'url': 'https://github.com/soumith/dcgan.torch'},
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
        max_events=10
    )
    
    print(f"生成 {len(events)} 个事件:")
    for event in events:
        print(f"  {event['year']}: {event['title']}")