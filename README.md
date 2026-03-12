# 课题历史可视化项目

一个自动从网络和PDF中提取课题发展历史，并生成交互式知识图谱和时间轴的工具。

## 功能特性

- 📚 **多源数据抓取**: 自动从GitHub、arXiv、维基百科等获取相关资料
- 🤖 **AI智能总结**: 使用大语言模型提取关键事件和关系
- 🕐 **时间轴展示**: 按时间顺序展示课题发展历程
- 🗺️ **知识图谱**: 交互式节点关系图，支持点击查看详情
- 📊 **JSON输出**: 标准化数据格式，便于后续分析

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行应用

```bash
streamlit run app.py
```

### 3. 使用方法

1. 在界面中输入课题说明文本
2. 上传相关PDF文件（可选）
3. 点击"生成历史图谱"按钮
4. 查看交互式时间轴和知识图谱

## 项目结构

```
topic-history-visualizer/
├── app.py                 # Streamlit主应用
├── main.py               # 命令行主程序
├── requirements.txt      # 依赖包
├── README.md            # 项目说明
├── data/                # 数据文件
│   ├── samples/         # 示例数据
│   └── outputs/         # 生成结果
├── src/                 # 源代码
│   ├── data_fetcher.py  # 数据抓取模块
│   ├── parser.py        # 解析模块
│   ├── summarizer.py    # 总结模块
│   ├── graph_builder.py # 图谱构建模块
│   └── visualizer.py    # 可视化模块
└── templates/           # 模板文件
```

## 核心模块说明

### data_fetcher.py
- 网络资料抓取（GitHub、arXiv、维基百科等）
- PDF文件解析
- 数据缓存机制

### parser.py
- 课题说明文本解析
- PDF内容提取
- 关键信息识别

### summarizer.py
- AI总结关键事件
- 提取时间、人物、描述
- 识别事件关系

### graph_builder.py
- 构建事件节点
- 建立事件关系
- 生成JSON数据

### visualizer.py
- 时间轴可视化
- 知识图谱交互
- 导出功能

## 输入格式

### 课题说明文本
```
课题名称：生成对抗网络（GANs）
描述：GANs是深度学习中的重要技术，用于生成逼真的数据...
```

### PDF文件
- 包含相关论文、报告、文档
- 支持PDF格式

## 输出格式

### JSON数据文件
```json
{
  "nodes": [
    {"id": 1, "year": 2014, "event": "GANs提出", "person": "Goodfellow et al.", "link": "https://arxiv.org/abs/1406.2661"}
  ],
  "edges": [
    {"source": 1, "target": 2, "relation": "DCGAN基于GANs"}
  ],
  "timeline": [
    {"year": 2014, "event": "GANs提出"}
  ]
}
```

### 可视化输出
- 交互式时间轴（Plotly）
- 知识图谱（NetworkX + Plotly）
- HTML导出文件

## 命令行使用

```bash
# 基本使用
python main.py --topic "生成对抗网络" --description "GANs是..."

# 带PDF文件
python main.py --topic "Transformer" --pdf papers/transformer.pdf

# 指定输出目录
python main.py --topic "BERT" --output ./results
```

## 示例

运行示例：
```bash
cd topic-history-visualizer
python main.py --topic "GANs" --description "生成对抗网络的发展历程"
```

## 依赖说明

- **Streamlit**: Web界面框架
- **Plotly**: 交互式图表
- **NetworkX**: 图论算法
- **PDFPlumber**: PDF解析
- **BeautifulSoup**: 网页解析
- **spaCy**: 自然语言处理
- **Transformers**: 预训练模型
- **Sentence-Transformers**: 文本嵌入

## 配置

创建 `.env` 文件：
```env
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
GITHUB_TOKEN=your_github_token
```

## 扩展功能

- 支持更多数据源（IEEE、ACM等）
- 多语言支持
- 批量处理
- API接口
- 数据导出（CSV、Excel）

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！

## 联系方式

如有问题，请提交Issue。