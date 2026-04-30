#!/bin/bash
# MarketScout 项目安装脚本

echo "🏦 正在安装 MarketScout..."

# 检查是否已经在 MarketScout 目录
dir="$(pwd)"
if [ ! -d "$dir/MarketScout" ]; then
    echo "未找到 MarketScout 目录，请确保你已经在 MarketScout 文件夹中执行此脚本。"
    exit 1
fi

cd "$dir/MarketScout"

# 安装依赖
echo "⚙️ 正在安装 Python 依赖..."
pip install -r requirements.txt

# 创建 .env 文件
echo "📋 正在配置环境变量..."
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "✅ 已创建 .env 文件，请编达 .env 文件并填入你的 OPENAI_API_KEY"
else
    echo "⚠️ .env 文件已存在，请确保已编达有效的 API Key"
fi

echo ""
echo "✅ 安装完成！"
echo ""
echo "接下来："
echo "1. 编达 .env 文件，填入你的 OPENAI_API_KEY"
echo "2. 运行: python market_scout.py"
echo ""
echo "📚 更多信息请参阅 README.md"