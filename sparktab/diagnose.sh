#!/bin/bash

echo "🔍 SparkTab 前端诊断工具"
echo "=========================="
echo ""

# 检查当前目录
echo "📁 当前目录: $(pwd)"
if [ ! -f "package.json" ]; then
    echo "❌ 错误: 不在 sparktab 目录中"
    exit 1
fi

# 检查 Node.js 版本
echo "🟢 Node.js 版本: $(node --version)"
NODE_VERSION=$(node -v | cut -d'v' -f2 | cut -d'.' -f1)
if [ "$NODE_VERSION" -lt 14 ]; then
    echo "⚠️  警告: Node.js 版本过低，建议升级至 14+ 版本"
fi

# 检查 npm 版本
echo "📦 npm 版本: $(npm --version)"

# 检查依赖安装
echo "🔍 检查关键依赖..."
if [ -d "node_modules/vue" ]; then
    echo "✅ Vue.js 已安装"
else
    echo "❌ Vue.js 未安装"
fi

if [ -d "node_modules/vue-router" ]; then
    echo "✅ Vue Router 已安装"
else
    echo "❌ Vue Router 未安装"
fi

if [ -d "node_modules/axios" ]; then
    echo "✅ Axios 已安装"
else
    echo "❌ Axios 未安装"
fi

# 检查关键文件
echo ""
echo "📋 检查关键文件..."
FILES=(
    "src/main.js"
    "src/App.vue"
    "src/router/index.js"
    "src/views/HomeView.vue"
    "src/assets/styles.css"
)

for file in "${FILES[@]}"; do
    if [ -f "$file" ]; then
        echo "✅ $file"
    else
        echo "❌ $file (缺失)"
    fi
done

# 检查端口占用
echo ""
echo "🌐 检查端口状态..."
if command -v lsof >/dev/null 2>&1; then
    if lsof -i:3000 >/dev/null 2>&1; then
        echo "⚠️  端口 3000 已被占用"
        echo "   使用的进程: $(lsof -ti:3000 | xargs ps -p | tail -1)"
    else
        echo "✅ 端口 3000 可用"
    fi
    
    if lsof -i:8611 >/dev/null 2>&1; then
        echo "✅ 后端服务运行中 (端口 8611)"
    else
        echo "❌ 后端服务未运行 (端口 8611)"
    fi
else
    echo "ℹ️  无法检查端口状态 (lsof 未安装)"
fi

echo ""
echo "💡 建议操作:"
echo "1. 如果依赖缺失，运行: npm install"
echo "2. 如果 Node.js 版本过低，请升级"
echo "3. 如果端口被占用，请先停止相关进程"
echo "4. 启动开发服务器: npm run serve"
echo "5. 访问测试页面: http://localhost:3000/test"
echo ""
echo "🚀 如果一切正常，运行启动脚本:"
echo "   chmod +x start_frontend.sh && ./start_frontend.sh"