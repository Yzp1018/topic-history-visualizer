# Topic History Visualizer - 课题历史可视化工具

[![Python](https://img.shields.io/badge/Python-3.14-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28-green.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

🚀 **交互式课题历史可视化工具** - 自动从网络和PDF中提取课题发展历史，生成3D动态知识图谱和时间轴。

## ✨ 功能特性

### 🎯 核心功能
- ✅ **自动数据抓取** - 从GitHub、arXiv、维基百科获取资料
- ✅ **PDF解析** - 支持上传PDF文件提取信息
- ✅ **AI智能总结** - 使用大模型API提取关键事件
- ✅ **3D动态可视化** - 支持鼠标拖动的3D知识图谱
- ✅ **交互式时间轴** - 可视化展示发展历程
- ✅ **迭代式扩展** - 逐步增加节点丰富图谱
- ✅ **时间范围选择** - 灵活筛选显示时间段

### 🎨 视觉效果
- **3D动态图谱** - 支持鼠标拖动旋转
- **无坐标轴设计** - 纯净视觉体验
- **放大缩小功能** - 可调整视图大小
- **自动旋转动画** - 平滑的展示效果

## 🚀 快速开始

### 1. 安装依赖
```bash
# 克隆项目
git clone https://github.com/yourusername/topic-history-visualizer.git
cd topic-history-visualizer

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# macOS/Linux
source venv/bin/activate
# Windows
venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

### 2. 启动Web应用
```bash
streamlit run app.py
```

### 3. 访问应用
打开浏览器访问: http://localhost:8501

## 📖 使用方法

### 基本使用
1. **输入课题名称** - 例如："GANs"、"Transformer"
2. **填写课题说明** - 描述课题背景和发展
3. **选择数据来源** - GitHub、arXiv、维基百科
4. **生成历史图谱** - 点击生成按钮

### 高级功能
- **时间范围选择** - 在侧边栏设置显示年份范围
- **迭代增加节点** - 点击"增加节点"逐步丰富图谱
- **3D交互** - 鼠标拖动旋转，滚轮缩放
- **详细信息** - 点击节点查看详细信息

## 📁 项目结构

```
topic-history-visualizer/
├── app.py              # Streamlit Web应用
├── main.py             # 命令行工具
├── demo.py             # 演示脚本
├── test.py             # 测试脚本
├── requirements.txt    # 依赖包
├── README.md           # 项目说明
├── QUICKSTART.md       # 快速开始指南
├── PROJECT_STRUCTURE.md # 项目结构说明
├── data/
│   ├── samples/        # 示例数据
│   │   ├── gans_example.json
│   │   ├── ai_development_example.json
│   │   └── emperor_power_example.json
│   └── outputs/        # 生成结果
├── src/                # 源代码模块
│   ├── data_fetcher.py # 数据抓取
│   ├── parser.py       # 解析器
│   ├── summarizer_ai.py # AI总结器
│   ├── iterative_generator.py # 迭代生成器
│   ├── graph_builder.py # 图谱构建
│   ├── visualizer_3d_fixed.py # 3D可视化
│   └── ...
└── venv/               # 虚拟环境
```

## 🎯 示例课题

### GANs发展史 (2014-2021)
- 2014: Ian Goodfellow提出GANs
- 2015: DCGAN关键突破
- 2016: CycleGAN提出
- 2017: StyleGAN突破

### AI发展史 (1950-2025)
- 1950: 图灵测试提出
- 1956: 达特茅斯会议
- 2012: AlexNet突破
- 2017: Transformer提出
- 2022: ChatGPT发布

### 中国皇帝权力演变史 (公元前221年-公元1912年)
- 公元前221年: 秦始皇统一中国
- 公元618年: 唐朝建立
- 公元1368年: 明朝建立
- 公元1644年: 清朝建立
- 公元1912年: 清朝灭亡

## 🔧 技术栈

### 后端
- **Python 3.14** - 主要编程语言
- **Streamlit** - Web应用框架
- **Plotly** - 3D可视化库
- **OpenAI API** - AI智能总结

### 数据源
- **GitHub** - 开源项目
- **arXiv** - 学术论文
- **维基百科** - 百科信息
- **PDF文件** - 本地文档

### 部署
- **本地运行** - 开发环境
- **Docker** - 容器化部署（可选）
- **云服务器** - 生产环境（可选）

## 📊 功能演示

### 3D知识图谱
- 鼠标拖动旋转视角
- 滚轮缩放调整大小
- 点击节点查看详细信息
- 自动旋转展示全貌

### 交互式时间轴
- 按年份排序事件
- 颜色渐变效果
- 悬停显示详情
- 点击查看详细信息

### 迭代扩展
- 初始生成20个节点
- 点击增加10个节点
- 逐步丰富知识图谱
- 支持多次迭代

## ⚙️ 配置选项

### API密钥配置
在侧边栏输入OpenAI API密钥以使用AI总结功能（可选）

### 数据源选择
- GitHub - 搜索开源项目
- arXiv - 搜索学术论文
- 维基百科 - 搜索百科信息
- Google Scholar - 搜索学术文献

### 显示设置
- 时间范围选择
- 节点数量控制
- 3D视图调整
- 自动旋转开关

## 📈 性能指标

- **启动时间**: < 5秒
- **生成速度**: 10-30秒（取决于数据量）
- **内存使用**: < 500MB
- **支持节点**: 10-100个

## 🤝 贡献指南

### 提交Issue
- 描述问题或建议
- 提供复现步骤
- 附上相关截图

### 提交PR
1. Fork项目
2. 创建特性分支
3. 提交更改
4. 创建Pull Request

### 代码规范
- 遵循PEP 8
- 添加文档字符串
- 编写测试用例

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 🙏 致谢

- [Streamlit](https://streamlit.io/) - Web应用框架
- [Plotly](https://plotly.com/) - 3D可视化库
- [OpenAI](https://openai.com/) - AI智能总结
- [GitHub](https://github.com/) - 代码托管

## 📞 联系方式

- 项目地址: https://github.com/yourusername/topic-history-visualizer
- 问题反馈: GitHub Issues

---

**开始您的课题历史可视化之旅吧！** 🚀