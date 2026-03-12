"""
数据抓取模块
从GitHub、arXiv、维基百科等获取课题相关资料
"""

import requests
import json
import time
from typing import List, Dict, Any
from urllib.parse import quote
import pdfplumber
from bs4 import BeautifulSoup


class DataFetcher:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
        })
    
    def search_github(self, query: str, max_results: int = 10) -> List[Dict[str, Any]]:
        """搜索GitHub相关项目"""
        try:
            # 使用GitHub Search API
            url = f"https://api.github.com/search/repositories"
            params = {
                'q': query,
                'sort': 'stars',
                'order': 'desc',
                'per_page': max_results
            }
            
            response = self.session.get(url, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                repos = []
                for item in data.get('items', []):
                    repos.append({
                        'name': item.get('name', ''),
                        'full_name': item.get('full_name', ''),
                        'description': item.get('description', ''),
                        'stars': item.get('stargazers_count', 0),
                        'url': item.get('html_url', ''),
                        'created_at': item.get('created_at', ''),
                        'language': item.get('language', ''),
                        'topics': item.get('topics', [])
                    })
                return repos
        except Exception as e:
            print(f"GitHub搜索失败: {e}")
        
        # 备用方案：使用GitHub网页搜索
        return self._search_github_web(query, max_results)
    
    def _search_github_web(self, query: str, max_results: int = 10) -> List[Dict[str, Any]]:
        """备用：网页搜索GitHub"""
        try:
            url = f"https://github.com/search"
            params = {'q': query}
            response = self.session.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                repos = []
                
                # 解析搜索结果
                for item in soup.find_all('li', class_='repo-list-item')[:max_results]:
                    title_elem = item.find('a', class_='v-align-middle')
                    if title_elem:
                        repos.append({
                            'name': title_elem.text.strip(),
                            'url': 'https://github.com' + title_elem.get('href', ''),
                            'description': item.find('p', class_='mb-1').text.strip() if item.find('p', class_='mb-1') else ''
                        })
                
                return repos
        except Exception as e:
            print(f"GitHub网页搜索失败: {e}")
        
        return []
    
    def search_arxiv(self, query: str, max_results: int = 10) -> List[Dict[str, Any]]:
        """搜索arXiv论文"""
        try:
            # 使用arXiv API
            url = "http://export.arxiv.org/api/query"
            params = {
                'search_query': f'all:{query}',
                'start': 0,
                'max_results': max_results,
                'sortBy': 'relevance',
                'sortOrder': 'descending'
            }
            
            response = self.session.get(url, params=params, timeout=15)
            if response.status_code == 200:
                # 解析XML响应
                import xml.etree.ElementTree as ET
                root = ET.fromstring(response.content)
                
                papers = []
                for entry in root.findall('{http://www.w3.org/2005/Atom}entry'):
                    paper = {
                        'title': entry.find('{http://www.w3.org/2005/Atom}title').text,
                        'summary': entry.find('{http://www.w3.org/2005/Atom}summary').text,
                        'authors': [author.text for author in entry.findall('{http://www.w3.org/2005/Atom}author/{http://www.w3.org/2005/Atom}name')],
                        'published': entry.find('{http://www.w3.org/2005/Atom}published').text,
                        'link': entry.find('{http://www.w3.org/2005/Atom}link').get('href'),
                        'pdf_link': None
                    }
                    
                    # 获取PDF链接
                    for link in entry.findall('{http://www.w3.org/2005/Atom}link'):
                        if link.get('title') == 'pdf':
                            paper['pdf_link'] = link.get('href')
                    
                    papers.append(paper)
                
                return papers
        except Exception as e:
            print(f"arXiv搜索失败: {e}")
        
        return []
    
    def search_wikipedia(self, query: str) -> Dict[str, Any]:
        """搜索维基百科"""
        try:
            # 使用Wikipedia API
            url = "https://en.wikipedia.org/w/api.php"
            params = {
                'action': 'query',
                'format': 'json',
                'titles': query,
                'prop': 'extracts|info',
                'exintro': True,
                'explaintext': True,
                'inprop': 'url'
            }
            
            response = self.session.get(url, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                pages = data.get('query', {}).get('pages', {})
                
                for page_id, page_data in pages.items():
                    if page_id != '-1':
                        return {
                            'title': page_data.get('title', ''),
                            'extract': page_data.get('extract', ''),
                            'url': page_data.get('fullurl', ''),
                            'pageid': page_id
                        }
        except Exception as e:
            print(f"维基百科搜索失败: {e}")
        
        return {}
    
    def parse_pdf(self, pdf_path: str) -> str:
        """解析PDF文件"""
        try:
            text = ""
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
            
            return text[:10000]  # 限制长度
        except Exception as e:
            print(f"PDF解析失败: {e}")
            return ""
    
    def search_google(self, query: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """搜索Google（需要API密钥）"""
        # 这里可以集成Google Custom Search API
        # 需要配置API密钥和CX
        return []
    
    def search_bing(self, query: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """搜索Bing（需要API密钥）"""
        # 这里可以集成Bing Search API
        # 需要配置API密钥
        return []
    
    def get_related_links(self, topic: str) -> List[Dict[str, Any]]:
        """获取相关链接"""
        links = []
        
        # 搜索GitHub
        github_repos = self.search_github(topic, max_results=5)
        for repo in github_repos:
            links.append({
                'source': 'GitHub',
                'title': repo['name'],
                'url': repo['url'],
                'description': repo['description']
            })
        
        # 搜索arXiv
        arxiv_papers = self.search_arxiv(topic, max_results=5)
        for paper in arxiv_papers:
            links.append({
                'source': 'arXiv',
                'title': paper['title'],
                'url': paper['link'],
                'description': paper['summary'][:200] + '...' if paper['summary'] else ''
            })
        
        # 搜索维基百科
        wiki_page = self.search_wikipedia(topic)
        if wiki_page:
            links.append({
                'source': 'Wikipedia',
                'title': wiki_page['title'],
                'url': wiki_page['url'],
                'description': wiki_page['extract'][:200] + '...' if wiki_page['extract'] else ''
            })
        
        return links


if __name__ == "__main__":
    # 测试
    fetcher = DataFetcher()
    
    print("测试GitHub搜索:")
    repos = fetcher.search_github("machine learning")
    print(f"找到 {len(repos)} 个仓库")
    
    print("\n测试arXiv搜索:")
    papers = fetcher.search_arxiv("deep learning")
    print(f"找到 {len(papers)} 篇论文")
    
    print("\n测试维基百科搜索:")
    wiki = fetcher.search_wikipedia("Artificial Intelligence")
    print(f"找到页面: {wiki.get('title', '无')}")
    
    print("\n测试获取相关链接:")
    links = fetcher.get_related_links("GAN")
    print(f"找到 {len(links)} 个相关链接")