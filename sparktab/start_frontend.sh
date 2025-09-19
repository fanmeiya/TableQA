#!/bin/bash

echo "🎨 Starting SparkTab Frontend..."

# 检查是否在正确的目录
if [ ! -f "package.json" ]; then
    echo "❌ Error: Please run this script from the sparktab directory"
    exit 1
fi

# 检查 Node.js 版本
NODE_VERSION=$(node -v | cut -d'v' -f2 | cut -d'.' -f1)
if [ "$NODE_VERSION" -lt 14 ]; then
    echo "❌ Error: Node.js version $NODE_VERSION is not supported"
    echo "💡 Please upgrade to Node.js 14.0.0 or higher"
    echo "📝 You can install Node.js from: https://nodejs.org/"
    exit 1
fi

echo "✅ Node.js version $(node -v) is compatible"

# 检查是否已安装依赖
if [ ! -d "node_modules" ]; then
    echo "📦 Installing dependencies..."
    npm install
fi

# 检查 axios 是否已安装
if [ ! -d "node_modules/axios" ]; then
    echo "📡 Installing axios..."
    npm install axios
fi

echo "🌟 Starting Vue.js development server..."
echo "🔗 Frontend will be available at http://localhost:3000"
echo "🔄 Press Ctrl+C to stop the server"
echo ""
echo "🔗 Backend API: http://localhost:8611"
echo "📚 API Docs: http://localhost:8611/docs"
echo ""

npm run serve