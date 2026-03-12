# 快速启动指南

## 5分钟快速开始

### 1. 安装依赖
```bash
cd topic-history-visualizer
pip install -r requirements.txt
```

### 2. 启动Web应用
```bash
streamlit run app.py
```

### 3. 在浏览器中访问
打开浏览器，访问: `http://localhost:8501`

### 4. 使用步骤
1. 输入课题名称（例如：GANs）
2. 输入课题说明（可选）
3. 上传相关PDF文件（可选）
4. 点击"生成历史图谱"按钮
5. 查看交互式时间轴和知识图谱

## 命令行使用

### 基本用法
```bash
python main.py --topic "GANs" --description "生成对抗网络发展历程"
```

### 带PDF文件
```bash
python main.py --topic "Transformer" --pdf papers/transformer.pdf
```

### 指定输出目录
```bash
python main.py --topic "BERT" --output ./results
```

### 详细输出
```bash
python main.py --topic "GANs" --verbose
```

## 示例课题

### GANs (生成对抗网络)
```bash
python main.py --topic "GANs" --description "生成对抗网络的发展历程"
```

### Transformer
```bash
python main.py --topic "Transformer" --description "Transformer模型的发展历程"
```

### BERT
```bash
python main.py --topic "BERT" --description "BERT预训练模型的发展历程"
```

## 输出文件说明

### 时间轴 HTML
- 文件: `*_timeline.html`
- 功能: 交互式时间轴，点击事件查看详情
- 使用: 双击在浏览器中打开

### 知识图谱 HTML
- 文件: `*_graph.html`
- 功能: 交互式知识图谱，点击节点查看详情
- 使用: 双击在浏览器中打开

### JSON 数据
- 文件: `*_graph.json`
- 功能: 完整的图谱数据，可用于进一步分析
- 使用: 可用Python、JavaScript等工具处理

## 常见问题

### Q: 为什么没有获取到数据？
A: 检查网络连接，确保可以访问GitHub、arXiv等网站。API可能有频率限制。

### Q: PDF解析失败怎么办？
A: 确保PDF文件可读，如果是扫描版PDF，可能需要OCR处理。

### Q: 如何调整事件数量？
A: 在命令行使用 `--max-events` 参数，或在Web界面调整滑块。

### Q: 如何自定义数据源？
A: 在Web界面的"数据来源"多选框中选择，或在代码中修改。

## 高级用法

### 批量处理
创建脚本批量处理多个课题：
```bash
#!/bin/bash
topics=("GANs" "Transformer" "BERT" "ViT")
for topic in "${topics[@]}"; do
    python main.py --topic "$topic" --description "$topic 发展历程"
done
```

### 自定义可视化
修改 `src/visualizer.py` 中的样式和布局。

### 添加新数据源
在 `src/data_fetcher.py` 中添加新的搜索方法。

## 开发调试

### 运行测试
```bash
python test.py
```

### 查看详细日志
```bash
streamlit run app.py --logger.level=debug
```

### 性能优化
- 减少 `max_events` 数量
- 关闭详细输出模式
- 使用缓存机制

## 获取帮助

### 查看帮助信息
```bash
python main.py --help
```

### 查看项目文档
- README.md: 项目说明
- PROJECT_STRUCTURE.md: 项目结构
- QUICKSTART.md: 快速启动指南

## 更新项目

### 拉取最新代码
```bash
git pull origin main
```

### 重新安装依赖
```bash
pip install -r requirements.txt --upgrade
```

## 贡献代码

1. Fork项目
2. 创建功能分支
3. 提交更改
4. 创建Pull Request

## 许可证

MIT License - 可自由使用和修改