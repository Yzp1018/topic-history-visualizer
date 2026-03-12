# GitHub上传指南

## 方法一：使用GitHub CLI（推荐）

### 1. 安装GitHub CLI（如果未安装）
```bash
# macOS
brew install gh

# 或访问 https://cli.github.com/ 下载
```

### 2. 登录GitHub
```bash
gh auth login
```
按照提示完成登录（会打开浏览器授权）

### 3. 运行上传脚本
```bash
cd /Users/a58/.openclaw/workspace/topic-history-visualizer
./upload_to_github.sh your-username topic-history-visualizer
```

## 方法二：手动上传

### 1. 创建GitHub仓库
1. 访问 https://github.com/new
2. 输入仓库名称：`topic-history-visualizer`
3. 选择公开仓库
4. 点击"Create repository"

### 2. 推送到GitHub
```bash
cd /Users/a58/.openclaw/workspace/topic-history-visualizer

# 设置远程仓库（替换your-username）
git remote add origin https://github.com/your-username/topic-history-visualizer.git

# 推送到GitHub
git push -u origin main
```

## 方法三：使用GitHub Desktop

### 1. 下载GitHub Desktop
访问 https://desktop.github.com/ 下载并安装

### 2. 添加仓库
1. 打开GitHub Desktop
2. File → Add Local Repository
3. 选择项目文件夹
4. 创建新仓库或连接到现有仓库

### 3. 提交和推送
1. 在GitHub Desktop中查看更改
2. 添加提交信息
3. 点击"Push to origin"

## 项目文件说明

### 核心文件
- `app.py` - Streamlit Web应用
- `main.py` - 命令行工具
- `demo.py` - 演示脚本
- `requirements.txt` - 依赖包

### 文档文件
- `README.md` - 项目说明
- `QUICKSTART.md` - 快速开始
- `PROJECT_STRUCTURE.md` - 项目结构
- `GITHUB_UPLOAD_GUIDE.md` - 上传指南

### 数据文件
- `data/samples/` - 示例数据
- `data/outputs/` - 生成结果

## 上传前准备

### 1. 清理敏感信息
```bash
# 检查是否有API密钥等敏感信息
grep -r "api_key\|password\|secret" .
```

### 2. 添加.gitignore
```bash
# 创建.gitignore文件
echo "__pycache__/" >> .gitignore
echo "*.pyc" >> .gitignore
echo ".env" >> .gitignore
echo "venv/" >> .gitignore
echo "data/outputs/*.html" >> .gitignore
```

### 3. 更新README
确保README.md包含：
- 项目简介
- 安装步骤
- 使用方法
- 示例截图

## 上传后的配置

### 1. 设置GitHub Pages（可选）
如果需要在线展示：
1. 进入仓库Settings
2. 选择Pages
3. 选择main分支和/root文件夹
4. 保存

### 2. 添加标签和描述
```bash
# 添加标签
gh repo edit topic-history-visualizer --add-topic python --add-topic visualization --add-topic streamlit

# 更新描述
gh repo edit topic-history-visualizer --description "交互式课题历史可视化工具"
```

### 3. 创建Release
```bash
gh release create v1.0.0 --title "Initial Release" --notes "第一个稳定版本"
```

## 常见问题

### Q: 推送时出现认证错误
A: 使用Personal Access Token:
```bash
git remote set-url origin https://YOUR_TOKEN@github.com/username/repo.git
```

### Q: 仓库太大推送失败
A: 清理大文件:
```bash
git filter-branch --tree-filter 'rm -f data/outputs/*.html' HEAD
```

### Q: 需要忽略某些文件
A: 创建.gitignore文件并添加忽略规则

## 项目展示建议

### 1. 添加演示截图
- Web应用界面截图
- 3D知识图谱效果
- 时间轴展示效果

### 2. 添加使用示例
- GANs发展史示例
- 皇帝权力变化示例
- 自定义课题示例

### 3. 添加技术文档
- 架构说明
- API文档
- 贡献指南

现在项目已经准备好上传到GitHub了！选择最适合您的方法开始上传吧。