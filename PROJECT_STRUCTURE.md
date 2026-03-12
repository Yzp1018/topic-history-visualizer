# 项目结构说明

## 目录结构

```
topic-history-visualizer/
├── app.py                    # Streamlit Web应用
├── main.py                   # 命令行主程序
├── test.py                   # 测试脚本
├── run.sh                    # 启动脚本
├── requirements.txt          # Python依赖
├── README.md                 # 项目说明
├── PROJECT_STRUCTURE.md      # 项目结构说明
├── data/
│   ├── samples/              # 示例数据
│   │   └── gans_example.json # GANs示例数据
│   └── outputs/              # 生成结果
├── src/                      # 源代码
│   ├── __init__.py
│   ├── data_fetcher.py       # 数据抓取模块
│   ├── parser.py             # 解析模块
│   ├── summarizer.py         # 总结模块
│   ├── graph_builder.py      # 图谱构建模块
│   └── visualizer.py         # 可视化模块
└── templates/                # 模板文件（可选）
```

## 模块功能

### 1. data_fetcher.py - 数据抓取模块
- **功能**: 从GitHub、arXiv、维基百科等获取课题相关资料
- **主要方法**:
  - `search_github()`: 搜索GitHub相关项目
  - `search_arxiv()`: 搜索arXiv论文
  - `search_wikipedia()`: 搜索维基百科
  - `parse_pdf()`: 解析PDF文件
  - `get_related_links()`: 获取相关链接

### 2. parser.py - 解析模块
- **功能**: 解析课题说明和PDF内容，提取关键信息
- **主要方法**:
  - `extract_key_info()`: 提取关键信息
  - `extract_years()`: 提取年份
  - `extract_persons()`: 提取人物名称
  - `extract_keywords()`: 提取关键词
  - `extract_event_phrases()`: 提取事件描述

### 3. summarizer.py - 总结模块
- **功能**: 使用AI总结关键事件和关系
- **主要方法**:
  - `generate_events()`: 生成事件列表
  - `_extract_events_from_wiki()`: 从维基百科提取事件
  - `_extract_events_from_arxiv()`: 从arXiv提取事件
  - `_extract_events_from_github()`: 从GitHub提取事件
  - `generate_event_relations()`: 生成事件关系

### 4. graph_builder.py - 图谱构建模块
- **功能**: 构建事件节点和关系边
- **主要方法**:
  - `build_graph()`: 构建知识图谱
  - `build_timeline()`: 构建时间轴
  - `export_json()`: 导出JSON文件
  - `get_graph_statistics()`: 获取统计信息

### 5. visualizer.py - 可视化模块
- **功能**: 生成交互式时间轴和知识图谱
- **主要方法**:
  - `create_timeline()`: 创建交互式时间轴
  - `create_knowledge_graph()`: 创建知识图谱
  - `create_combined_visualization()`: 创建综合可视化

## 数据流

```
输入(课题说明 + PDF) 
    ↓
数据抓取(网络资料)
    ↓
解析(提取关键信息)
    ↓
总结(AI生成事件)
    ↓
构建(节点和边)
    ↓
可视化(时间轴 + 图谱)
    ↓
输出(JSON + HTML)
```

## 使用方式

### 1. Web界面 (推荐)
```bash
cd topic-history-visualizer
pip install -r requirements.txt
streamlit run app.py
```

### 2. 命令行
```bash
cd topic-history-visualizer
python main.py --topic "GANs" --description "生成对抗网络发展历程"
```

### 3. 测试
```bash
cd topic-history-visualizer
python test.py
```

## 输出文件

### JSON数据文件
- `*_graph.json`: 完整的图谱数据（节点、边、时间轴）
- `*_events.json`: 事件详情数据

### HTML可视化文件
- `*_timeline.html`: 交互式时间轴
- `*_graph.html`: 交互式知识图谱

### 报告文件
- `*_report.md`: 详细报告

## 配置说明

### 环境变量 (可选)
创建 `.env` 文件:
```env
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
GITHUB_TOKEN=your_github_token
```

### 自定义配置
在 `main.py` 中可以调整:
- `max_events`: 最大事件数量
- `output`: 输出目录
- `verbose`: 详细输出模式

## 扩展功能

### 支持更多数据源
- IEEE Xplore
- ACM Digital Library
- Google Scholar
- Semantic Scholar

### 高级功能
- 多语言支持
- 批量处理
- API接口
- 数据导出（CSV、Excel）
- 机器学习增强的事件提取

## 依赖说明

### 核心依赖
- **Streamlit**: Web界面框架
- **Plotly**: 交互式图表
- **NetworkX**: 图论算法
- **PDFPlumber**: PDF解析
- **BeautifulSoup**: 网页解析

### AI相关
- **spaCy**: 自然语言处理
- **Transformers**: 预训练模型
- **Sentence-Transformers**: 文本嵌入

### 网络请求
- **Requests**: HTTP客户端
- **aiohttp**: 异步HTTP

## 注意事项

1. **API限制**: GitHub和arXiv API有请求频率限制
2. **网络依赖**: 需要网络连接获取外部数据
3. **PDF解析**: 复杂PDF可能解析不完整
4. **AI总结**: 依赖大语言模型，可能需要API密钥

## 许可证

MIT License

## 贡献指南

1. Fork项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建Pull Request