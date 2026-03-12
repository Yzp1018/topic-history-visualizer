#!/bin/bash

# 课题历史可视化项目 - 启动脚本

echo "🚀 启动课题历史可视化工具..."

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到Python3"
    exit 1
fi

# 检查依赖
echo "📦 检查依赖..."
pip3 install -r requirements.txt

# 创建数据目录
mkdir -p data/outputs

# 启动Streamlit应用
echo "🌐 启动Web应用..."
streamlit run app.py --server.port 8501 --server.address 0.0.0.0

# 或者运行命令行版本
# echo "命令行版本:"
# echo "python3 main.py --topic 'GANs' --description '生成对抗网络发展历程'"