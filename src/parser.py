"""
解析模块
解析课题说明和PDF内容，提取关键信息
"""

import re
from typing import Dict, List, Any
from datetime import datetime


class TopicParser:
    def __init__(self):
        self.year_patterns = [
            r'\b(19|20)\d{2}\b',  # 年份模式
            r'\b\d{4}\b'
        ]
        
        self.person_patterns = [
            r'[A-Z][a-z]+ [A-Z][a-z]+',  # 英文人名
            r'[\u4e00-\u9fff]+[\s\u3000]?[\u4e00-\u9fff]+',  # 中文人名
        ]
    
    def extract_key_info(self, text: str) -> Dict[str, Any]:
        """提取关键信息"""
        if not text:
            return {}
        
        info = {
            'years': self.extract_years(text),
            'persons': self.extract_persons(text),
            'keywords': self.extract_keywords(text),
            'events': self.extract_event_phrases(text),
            'organizations': self.extract_organizations(text)
        }
        
        return info
    
    def extract_years(self, text: str) -> List[int]:
        """提取年份"""
        years = []
        for pattern in self.year_patterns:
            matches = re.findall(pattern, text)
            for match in matches:
                try:
                    year = int(match)
                    if 1900 <= year <= datetime.now().year:
                        years.append(year)
                except ValueError:
                    continue
        
        return sorted(list(set(years)))
    
    def extract_persons(self, text: str) -> List[str]:
        """提取人物名称"""
        persons = []
        
        # 英文人名模式
        name_pattern = r'\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)+)\b'
        matches = re.findall(name_pattern, text)
        persons.extend(matches)
        
        # 中文人名模式（简单匹配）
        chinese_pattern = r'[\u4e00-\u9fff]{2,4}(?:先生|女士|教授|博士|研究员)?'
        matches = re.findall(chinese_pattern, text)
        persons.extend(matches)
        
        # 去重和过滤
        persons = list(set(persons))
        persons = [p for p in persons if len(p) > 1 and not p.isdigit()]
        
        return persons[:20]  # 限制数量
    
    def extract_keywords(self, text: str, top_n: int = 20) -> List[str]:
        """提取关键词"""
        # 简单的关键词提取（可以使用TF-IDF或更高级的方法）
        words = re.findall(r'\b[a-zA-Z\u4e00-\u9fff]{3,}\b', text.lower())
        
        # 过滤停用词
        stop_words = {'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'been', 'be', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'must', 'can', 'this', 'that', 'these', 'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they', 'what', 'which', 'who', 'when', 'where', 'why', 'how', '的', '了', '和', '与', '在', '是', '有', '就', '都', '而', '及', '等', '等'}
        
        word_count = {}
        for word in words:
            if word not in stop_words and len(word) > 1:
                word_count[word] = word_count.get(word, 0) + 1
        
        # 按频率排序
        sorted_words = sorted(word_count.items(), key=lambda x: x[1], reverse=True)
        
        return [word for word, count in sorted_words[:top_n]]
    
    def extract_event_phrases(self, text: str) -> List[str]:
        """提取事件描述短语"""
        events = []
        
        # 匹配事件描述模式
        event_patterns = [
            r'(?:提出|发表|发布|创建|开发|实现|突破|进展|改进|优化|应用|使用|研究|分析|总结|回顾|展望)[^。！？\n]{10,50}',
            r'(?:was proposed|published|created|developed|implemented|breakthrough|progress|improved|optimized|applied|used|studied|analyzed|reviewed|looked forward to)[^.!?\n]{10,50}',
        ]
        
        for pattern in event_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            events.extend(matches)
        
        return events[:15]
    
    def extract_organizations(self, text: str) -> List[str]:
        """提取组织机构"""
        orgs = []
        
        # 大学和研究机构模式
        university_pattern = r'(?:University|College|Institute|Laboratory|Lab|研究中心|实验室|大学|学院)[^。！？\n]{5,30}'
        matches = re.findall(university_pattern, text, re.IGNORECASE)
        orgs.extend(matches)
        
        # 公司模式
        company_pattern = r'(?:Google|Microsoft|Facebook|Amazon|Apple|OpenAI|DeepMind|百度|腾讯|阿里|华为)[^。！？\n]{0,20}'
        matches = re.findall(company_pattern, text, re.IGNORECASE)
        orgs.extend(matches)
        
        return list(set(orgs))
    
    def parse_timeline(self, events: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """解析时间线"""
        timeline = []
        
        for event in events:
            year = event.get('year')
            title = event.get('title', '')
            description = event.get('description', '')
            
            if year and title:
                timeline.append({
                    'year': year,
                    'event': title,
                    'description': description[:100] + '...' if len(description) > 100 else description
                })
        
        # 按年份排序
        timeline.sort(key=lambda x: x['year'])
        
        return timeline
    
    def clean_text(self, text: str) -> str:
        """清理文本"""
        if not text:
            return ""
        
        # 去除多余空格
        text = re.sub(r'\s+', ' ', text)
        
        # 去除特殊字符
        text = re.sub(r'[\r\n\t]+', ' ', text)
        
        # 去除多余标点
        text = re.sub(r'[。！？]+', '。', text)
        
        return text.strip()


if __name__ == "__main__":
    # 测试
    parser = TopicParser()
    
    test_text = """
    生成对抗网络（GANs）由Ian Goodfellow等人在2014年提出。
    2016年，Radford等人提出了DCGAN，这是GANs的重要突破。
    2017年，Google DeepMind发布了StyleGAN。
    2018年，NVIDIA发布了StyleGAN2。
    相关研究由MIT、Stanford、Google、Facebook等机构进行。
    """
    
    info = parser.extract_key_info(test_text)
    print("提取的关键信息:")
    print(f"年份: {info['years']}")
    print(f"人物: {info['persons']}")
    print(f"关键词: {info['keywords']}")
    print(f"事件: {info['events']}")
    print(f"组织: {info['organizations']}")