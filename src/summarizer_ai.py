"""
AI总结模块
使用大模型API总结关键事件和关系
"""

import json
import re
from typing import List, Dict, Any
from datetime import datetime
import requests


class AISummarizer:
    def __init__(self, api_key: str = None, model: str = "gpt-4"):
        """
        初始化AI总结器
        
        Args:
            api_key: OpenAI API密钥
            model: 使用的模型名称
        """
        self.api_key = api_key
        self.model = model
        self.base_url = "https://api.openai.com/v1"
        
        # 如果没有API密钥，使用本地模拟
        if not api_key:
            self.use_local = True
        else:
            self.use_local = False
    
    def generate_events(self, topic: str, description: str = None, 
                       github_data: List[Dict] = None,
                       arxiv_data: List[Dict] = None,
                       wiki_data: Dict = None,
                       max_events: int = 20) -> List[Dict[str, Any]]:
        """使用AI生成事件列表"""
        
        if self.use_local:
            return self._generate_events_local(topic, description, github_data, arxiv_data, wiki_data, max_events)
        else:
            return self._generate_events_ai(topic, description, github_data, arxiv_data, wiki_data, max_events)
    
    def _generate_events_ai(self, topic: str, description: str = None,
                           github_data: List[Dict] = None,
                           arxiv_data: List[Dict] = None,
                           wiki_data: Dict = None,
                           max_events: int = 20) -> List[Dict[str, Any]]:
        """使用AI API生成事件"""
        
        # 构建提示词
        prompt = self._build_prompt(topic, description, github_data, arxiv_data, wiki_data, max_events)
        
        try:
            # 调用OpenAI API
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": self.model,
                    "messages": [
                        {
                            "role": "system",
                            "content": "你是一个专业的学术历史分析助手。请从提供的资料中提取关键事件，按时间顺序排列，并提供详细描述。"
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    "max_tokens": 2000,
                    "temperature": 0.7
                }
            )
            
            if response.status_code == 200:
                result = response.json()
                events_text = result['choices'][0]['message']['content']
                
                # 解析AI返回的事件
                events = self._parse_ai_events(events_text)
                return events[:max_events]
            else:
                print(f"API调用失败: {response.status_code}")
                return self._generate_events_local(topic, description, github_data, arxiv_data, wiki_data, max_events)
                
        except Exception as e:
            print(f"AI生成事件时出错: {e}")
            return self._generate_events_local(topic, description, github_data, arxiv_data, wiki_data, max_events)
    
    def _build_prompt(self, topic: str, description: str = None,
                     github_data: List[Dict] = None,
                     arxiv_data: List[Dict] = None,
                     wiki_data: Dict = None,
                     max_events: int = 20) -> str:
        """构建AI提示词"""
        
        prompt = f"""
请分析以下课题：{topic}

课题描述：
{description if description else '无'}

相关资料：
"""
        
        # 添加维基百科资料
        if wiki_data and wiki_data.get('extract'):
            prompt += f"\n维基百科摘要：\n{wiki_data['extract'][:1000]}"
        
        # 添加arXiv论文
        if arxiv_data:
            prompt += f"\narXiv论文（{len(arxiv_data)}篇）：\n"
            for i, paper in enumerate(arxiv_data[:5]):
                prompt += f"{i+1}. {paper.get('title', '')} - {paper.get('published', '')}\n"
        
        # 添加GitHub项目
        if github_data:
            prompt += f"\nGitHub项目（{len(github_data)}个）：\n"
            for i, repo in enumerate(github_data[:5]):
                prompt += f"{i+1}. {repo.get('name', '')} - {repo.get('created_at', '')}\n"
        
        prompt += f"""
请提取{max_events}个关键事件，按时间顺序排列。

格式要求：
1. 每个事件一行
2. 格式：年份 | 事件标题 | 详细描述 | 人物 | 来源
3. 示例：2014 | GANs提出 | Ian Goodfellow提出生成对抗网络 | Ian Goodfellow | arXiv

请直接返回事件列表，不要其他解释。
"""
        
        return prompt
    
    def _parse_ai_events(self, events_text: str) -> List[Dict[str, Any]]:
        """解析AI返回的事件文本"""
        events = []
        
        lines = events_text.strip().split('\n')
        
        for line in lines:
            line = line.strip()
            if not line or '|' not in line:
                continue
            
            parts = line.split('|')
            if len(parts) >= 3:
                try:
                    year = int(parts[0].strip())
                    title = parts[1].strip()
                    description = parts[2].strip() if len(parts) > 2 else ''
                    person = parts[3].strip() if len(parts) > 3 else 'Unknown'
                    source = parts[4].strip() if len(parts) > 4 else 'AI'
                    
                    events.append({
                        'year': year,
                        'title': title,
                        'description': description,
                        'person': person,
                        'source': source,
                        'link': ''
                    })
                except ValueError:
                    continue
        
        return events
    
    def _generate_events_local(self, topic: str, description: str = None,
                              github_data: List[Dict] = None,
                              arxiv_data: List[Dict] = None,
                              wiki_data: Dict = None,
                              max_events: int = 20) -> List[Dict[str, Any]]:
        """本地生成事件（无API时使用）"""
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
            published = paper.get('published', '')
            year = int(published[:4]) if published else datetime.now().year
            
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
            event_id = f"{event.get('year', '')}-{event.get('title', '')}"
            
            if event_id not in seen:
                seen.add(event_id)
                unique_events.append(event)
        
        return unique_events
    
    def _sort_events_by_year(self, events: List[Dict]) -> List[Dict]:
        """按年份排序事件"""
        return sorted(events, key=lambda x: x.get('year', 0))


if __name__ == "__main__":
    # 测试
    summarizer = AISummarizer()
    
    # 模拟数据
    wiki_data = {
        'extract': '2014年，Ian Goodfellow提出生成对抗网络（GANs）。2016年，DCGAN取得重要突破。2017年，CycleGAN提出。'
    }
    
    events = summarizer.generate_events(
        topic="GANs",
        description="生成对抗网络发展历程",
        wiki_data=wiki_data,
        max_events=10
    )
    
    print(f"生成 {len(events)} 个事件:")
    for event in events:
        print(f"  {event['year']}: {event['title']}")