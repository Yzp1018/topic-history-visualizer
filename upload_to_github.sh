#!/bin/bash

# GitHub上传脚本
# 使用方法: ./upload_to_github.sh <your-github-username> <repository-name>

USERNAME=$1
REPO_NAME=$2

if [ -z "$USERNAME" ] || [ -z "$REPO_NAME" ]; then
    echo "用法: ./upload_to_github.sh <你的GitHub用户名> <仓库名称>"
    echo "示例: ./upload_to_github.sh yourusername topic-history-visualizer"
    exit 1
fi

echo "🚀 开始上传项目到GitHub..."
echo "用户名: $USERNAME"
echo "仓库名: $REPO_NAME"

# 1. 初始化Git仓库（如果还没有）
if [ ! -d .git ]; then
    echo "📝 初始化Git仓库..."
    git init
fi

# 2. 添加所有文件
echo "📁 添加文件到Git..."
git add .

# 3. 提交更改
echo "💾 提交更改..."
git commit -m "Initial commit: Topic History Visualizer project"

# 4. 创建GitHub仓库（需要GitHub CLI）
echo "🌐 创建GitHub仓库..."
gh repo create $REPO_NAME --public --description "Topic History Visualizer - 交互式课题历史可视化工具" --remote origin --push

# 5. 推送到GitHub
echo "⬆️ 推送到GitHub..."
git push -u origin main

echo "✅ 上传完成！"
echo "📁 仓库地址: https://github.com/$USERNAME/$REPO_NAME"
echo ""
echo "接下来可以:"
echo "1. 访问仓库地址查看项目"
echo "2. 添加README.md文件"
echo "3. 设置GitHub Pages展示Demo"