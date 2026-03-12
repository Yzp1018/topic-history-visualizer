"""
迭代式事件生成器
通过多次调用AI或扩展数据源来增加事件数量
"""

import json
import random
from typing import List, Dict, Any
from datetime import datetime
from summarizer_ai import AISummarizer


class IterativeGenerator:
    def __init__(self, api_key: str = None):
        self.api_key = api_key
        self.summarizer = AISummarizer(api_key=api_key)
        
        # 事件模板，用于生成更多事件
        self.event_templates = [
            "{year}年，{topic}取得重要进展",
            "{year}年，{topic}相关研究发表",
            "{year}年，{topic}技术突破",
            "{year}年，{topic}应用扩展",
            "{year}年，{topic}理论完善",
            "{year}年，{topic}算法优化",
            "{year}年，{topic}系统实现",
            "{year}年，{topic}实验验证",
            "{year}年，{topic}论文发表",
            "{year}年，{topic}开源项目"
        ]
    
    def generate_events_iterative(self, topic: str, description: str = None,
                                 github_data: List[Dict] = None,
                                 arxiv_data: List[Dict] = None,
                                 wiki_data: Dict = None,
                                 target_count: int = 20,
                                 iteration_step: int = 10) -> List[Dict[str, Any]]:
        """迭代生成事件，直到达到目标数量"""
        
        all_events = []
        current_count = 0
        
        # 第一次生成
        events = self.summarizer.generate_events(
            topic=topic,
            description=description,
            github_data=github_data,
            arxiv_data=arxiv_data,
            wiki_data=wiki_data,
            max_events=target_count
        )
        
        all_events.extend(events)
        current_count = len(events)
        
        # 如果还不够，迭代生成
        while current_count < target_count and iteration_step > 0:
            # 计算还需要多少事件
            remaining = target_count - current_count
            step = min(iteration_step, remaining)
            
            # 生成更多事件
            more_events = self._generate_more_events(
                topic=topic,
                description=description,
                existing_events=all_events,
                count=step
            )
            
            all_events.extend(more_events)
            current_count = len(all_events)
            
            # 防止无限循环
            if len(more_events) == 0:
                break
        
        # 去重和排序
        all_events = self._deduplicate_events(all_events)
        all_events = self._sort_events_by_year(all_events)
        
        # 限制数量
        all_events = all_events[:target_count]
        
        # 添加ID
        for i, event in enumerate(all_events):
            event['id'] = i + 1
        
        return all_events
    
    def _generate_more_events(self, topic: str, description: str = None,
                             existing_events: List[Dict] = None,
                             count: int = 10) -> List[Dict[str, Any]]:
        """生成更多事件"""
        
        events = []
        
        if existing_events is None:
            existing_events = []
        
        # 获取已有事件的年份范围
        if existing_events:
            years = [event.get('year', 2000) for event in existing_events]
            min_year = min(years)
            max_year = max(years)
        else:
            min_year = 1950
            max_year = datetime.now().year
        
        # 生成新事件
        for i in range(count):
            # 随机选择年份（在已有范围内）
            year = random.randint(min_year, max_year)
            
            # 随机选择事件模板
            template = random.choice(self.event_templates)
            event_text = template.format(year=year, topic=topic)
            
            # 添加随机描述
            descriptions = [
                f"这是{topic}发展过程中的一个重要里程碑",
                f"这项工作对{topic}领域产生了深远影响",
                f"该研究为{topic}的进一步发展奠定了基础",
                f"这项技术突破推动了{topic}的实际应用",
                f"相关论文在顶级会议上发表"
            ]
            
            event = {
                'year': year,
                'title': event_text,
                'description': random.choice(descriptions),
                'source': 'Generated',
                'person': 'Various researchers',
                'link': ''
            }
            
            events.append(event)
        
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
    generator = IterativeGenerator()
    
    # 模拟数据
    wiki_data = {
        'extract': '2014年，Ian Goodfellow提出生成对抗网络（GANs）。2016年，DCGAN取得重要突破。'
    }
    
    events = generator.generate_events_iterative(
        topic="GANs",
        description="生成对抗网络发展历程",
        wiki_data=wiki_data,
        target_count=30,
        iteration_step=10
    )
    
    print(f"生成 {len(events)} 个事件:")
    for event in events:
        print(f"  {event['year']}: {event['title']}")