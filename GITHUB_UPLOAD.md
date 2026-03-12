# GitHub上传指南

## 项目名称
Topic History Visualizer - 课题历史可视化工具

## 项目简介
一个自动从网络和PDF中提取课题发展历史，生成交互式3D知识图谱和时间轴的工具。

## 主要功能
- ✅ 自动抓取GitHub、arXiv、维基百科数据
- ✅ 支持PDF文件解析
- ✅ AI智能总结关键事件
- ✅ 3D动态知识图谱（支持鼠标拖动）
- ✅ 交互式时间轴
- ✅ 迭代式节点增加
- ✅ 时间范围选择
- ✅ 支持OpenAI API

## 技术栈
- Python 3.14
- Streamlit (Web界面)
- Plotly (3D可视化)
- OpenAI API (AI总结)

## 快速开始

### 1. 安装依赖
```bash
cd topic-history-visualizer
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. 启动Web应用
```bash
streamlit run app.py
```

### 3. 访问应用
打开浏览器访问: http://localhost:8501

## 项目结构
```
topic-history-visualizer/
├── app.py              # Streamlit Web应用
├── main.py             # 命令行工具
├── demo.py             # 演示脚本
├── requirements.txt    # 依赖包
├── README.md           # 项目说明
├── data/
│   ├── samples/        # 示例数据
│   └── outputs/        # 生成结果
└── src/                # 源代码模块
```

## 示例数据
- GANs发展史 (2014-2021)
- AI发展史 (1950-2025)
- 中国皇帝权力演变史 (公元前221年-公元1912年)

## 配置OpenAI API
在侧边栏输入OpenAI API密钥以使用AI总结功能（可选）

## 许可证
MIT License