<template>
  <div class="bg-gray-50 text-gray-800">

    <!-- 移动端侧边栏切换按钮 -->
    <button @click="toggleSidebar" class="sidebar-toggle fixed top-4 left-4 z-50 bg-gray-800 text-white p-2 rounded-md md:hidden">
      <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"></path>
      </svg>
    </button>

    <!-- 侧边导航栏 -->
    <nav :class="['sidebar fixed left-0 top-0 h-screen w-64 overflow-y-auto z-40', { 'open': sidebarOpen }]">
      <div class="p-6">
        <h1 class="text-2xl font-bold text-white mb-2">SparkTab</h1>
        <p class="text-gray-300 text-sm mb-8">智能表格解析与问答平台</p>
        
        <ul class="space-y-2">
          <li><a href="#overview" @click="scrollToSection('#overview')" class="block text-gray-300 hover:text-white py-2 px-4 rounded">系统概述</a></li>
          <li><a href="#architecture" @click="scrollToSection('#architecture')" class="block text-gray-300 hover:text-white py-2 px-4 rounded">架构设计</a></li>
          <li><a href="#core-features" @click="scrollToSection('#core-features')" class="block text-gray-300 hover:text-white py-2 px-4 rounded">核心功能</a></li>
          <li><a href="#parsing-engine" @click="scrollToSection('#parsing-engine')" class="block text-gray-300 hover:text-white py-2 px-4 rounded">解析引擎</a></li>
          <li><a href="#ai-analysis" @click="scrollToSection('#ai-analysis')" class="block text-gray-300 hover:text-white py-2 px-4 rounded">智能分析</a></li>
          <li><a href="#api-reference" @click="scrollToSection('#api-reference')" class="block text-gray-300 hover:text-white py-2 px-4 rounded">API接口</a></li>
          <li><a href="#performance" @click="scrollToSection('#performance')" class="block text-gray-300 hover:text-white py-2 px-4 rounded">性能指标</a></li>
          <li><a href="#deployment" @click="scrollToSection('#deployment')" class="block text-gray-300 hover:text-white py-2 px-4 rounded">部署说明</a></li>
          <li><a href="#troubleshooting" @click="scrollToSection('#troubleshooting')" class="block text-gray-300 hover:text-white py-2 px-4 rounded">故障排除</a></li>
        </ul>
      </div>
    </nav>

    <!-- 主要内容区域 -->
    <main class="main-content ml-64 min-h-screen">
      
      <!-- 头部横幅 -->
      <header class="gradient-bg text-white py-16 px-8">
        <div class="max-w-6xl mx-auto">
          <h1 class="text-5xl font-bold mb-4">SparkTab 技术文档</h1>
          <p class="text-xl opacity-90 mb-6">基于多模态视觉解析与星火大模型的智能表格问答平台</p>
          <div class="flex space-x-4">
            <span class="status-badge status-stable">v2.1.0 稳定版</span>
            <span class="status-badge status-beta">多模态解析 Beta</span>
            <span class="status-badge status-experimental">实时协作 实验版</span>
          </div>
        </div>
      </header>

      <div class="max-w-6xl mx-auto px-8 py-12">

        <!-- 系统概述 -->
        <section id="overview" class="mb-16">
          <h2 class="text-3xl font-bold mb-8 text-gray-800 border-b-2 border-blue-500 pb-2">🚀 系统概述</h2>
          
          <div class="grid md:grid-cols-2 gap-8 mb-8">
            <div class="tech-card p-6 rounded-xl shadow-lg">
              <h3 class="text-xl font-semibold mb-4 text-gray-800">产品定位</h3>
              <p class="text-gray-600 leading-relaxed">
                SparkTab 是一款革命性的智能表格处理平台，专为复杂表格解析与深度分析而设计。结合先进的计算机视觉技术和大型语言模型，实现从图像到结构化数据的无损转换，并提供智能化的数据洞察服务。
              </p>
            </div>
            
            <div class="tech-card p-6 rounded-xl shadow-lg">
              <h3 class="text-xl font-semibold mb-4 text-gray-800">技术优势</h3>
              <ul class="text-gray-600 space-y-2">
                <li>• <strong>超高精度：</strong>表格解析准确率达到 96.8%，超越 Mathpix</li>
                <li>• <strong>复杂结构：</strong>支持跨行跨列、嵌套公式、多层表头</li>
                <li>• <strong>多模态融合：</strong>视觉+语言模型协同工作</li>
                <li>• <strong>实时处理：</strong>平均响应时间小于3秒</li>
              </ul>
            </div>
          </div>

          <div class="tech-card p-8 rounded-xl shadow-lg">
            <h3 class="text-xl font-semibold mb-6 text-gray-800">应用场景</h3>
            <div class="grid md:grid-cols-4 gap-4">
              <div class="text-center p-4 bg-blue-50 rounded-lg">
                <div class="text-3xl mb-2">📊</div>
                <h4 class="font-medium">科研论文</h4>
                <p class="text-sm text-gray-600 mt-1">数据表格提取与验证</p>
              </div>
              <div class="text-center p-4 bg-green-50 rounded-lg">
                <div class="text-3xl mb-2">💼</div>
                <h4 class="font-medium">商业分析</h4>
                <p class="text-sm text-gray-600 mt-1">财务报表智能解读</p>
              </div>
              <div class="text-center p-4 bg-purple-50 rounded-lg">
                <div class="text-3xl mb-2">🎓</div>
                <h4 class="font-medium">教育培训</h4>
                <p class="text-sm text-gray-600 mt-1">试卷答案自动批改</p>
              </div>
              <div class="text-center p-4 bg-orange-50 rounded-lg">
                <div class="text-3xl mb-2">🏥</div>
                <h4 class="font-medium">医疗健康</h4>
                <p class="text-sm text-gray-600 mt-1">病历表格数字化</p>
              </div>
            </div>
          </div>
        </section>

        <!-- 架构设计 -->
        <section id="architecture" class="mb-16">
          <h2 class="text-3xl font-bold mb-8 text-gray-800 border-b-2 border-blue-500 pb-2">🏗️ 架构设计</h2>
          
          <div class="tech-card p-8 rounded-xl shadow-lg mb-8">
            <h3 class="text-xl font-semibold mb-6 text-gray-800">整体架构图</h3>
            <div class="bg-gray-100 p-6 rounded-lg text-center">
              <div class="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
                <div class="bg-blue-100 p-4 rounded-lg">
                  <h4 class="font-semibold text-blue-800">前端层</h4>
                  <p class="text-sm text-blue-600 mt-2">React + TypeScript<br/>TailwindCSS</p>
                </div>
                <div class="bg-green-100 p-4 rounded-lg">
                  <h4 class="font-semibold text-green-800">服务层</h4>
                  <p class="text-sm text-green-600 mt-2">FastAPI + Python<br/>异步处理</p>
                </div>
                <div class="bg-purple-100 p-4 rounded-lg">
                  <h4 class="font-semibold text-purple-800">AI引擎</h4>
                  <p class="text-sm text-purple-600 mt-2">星火大模型<br/>视觉解析模型</p>
                </div>
              </div>
              <div class="text-sm text-gray-600">
                <p>↕️</p>
                <div class="bg-orange-100 p-4 rounded-lg inline-block">
                  <h4 class="font-semibold text-orange-800">数据层</h4>
                  <p class="text-sm text-orange-600 mt-2">PostgreSQL + Redis + MinIO</p>
                </div>
              </div>
            </div>
          </div>

          <div class="grid md:grid-cols-2 gap-8">
            <div class="tech-card p-6 rounded-xl shadow-lg">
              <h3 class="text-xl font-semibold mb-4 text-gray-800">核心组件</h3>
              <ul class="space-y-3 text-gray-600">
                <li><strong>视觉解析引擎：</strong>OCR + 表格结构识别</li>
                <li><strong>LaTeX生成器：</strong>结构化代码生成与优化</li>
                <li><strong>问答引擎：</strong>基于星火大模型的智能对话</li>
                <li><strong>格式转换器：</strong>支持Excel/Markdown/HTML导出</li>
                <li><strong>缓存系统：</strong>Redis分布式缓存</li>
              </ul>
            </div>

            <div class="tech-card p-6 rounded-xl shadow-lg">
              <h3 class="text-xl font-semibold mb-4 text-gray-800">技术栈</h3>
              <div class="space-y-4">
                <div>
                  <h4 class="font-medium text-gray-700 mb-2">前端技术</h4>
                  <div class="flex flex-wrap gap-2">
                    <span class="px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-sm">React 18</span>
                    <span class="px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-sm">TypeScript</span>
                    <span class="px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-sm">Vite</span>
                  </div>
                </div>
                <div>
                  <h4 class="font-medium text-gray-700 mb-2">后端技术</h4>
                  <div class="flex flex-wrap gap-2">
                    <span class="px-3 py-1 bg-green-100 text-green-800 rounded-full text-sm">FastAPI</span>
                    <span class="px-3 py-1 bg-green-100 text-green-800 rounded-full text-sm">PyTorch</span>
                    <span class="px-3 py-1 bg-green-100 text-green-800 rounded-full text-sm">OpenCV</span>
                  </div>
                </div>
                <div>
                  <h4 class="font-medium text-gray-700 mb-2">基础设施</h4>
                  <div class="flex flex-wrap gap-2">
                    <span class="px-3 py-1 bg-purple-100 text-purple-800 rounded-full text-sm">Docker</span>
                    <span class="px-3 py-1 bg-purple-100 text-purple-800 rounded-full text-sm">Kubernetes</span>
                    <span class="px-3 py-1 bg-purple-100 text-purple-800 rounded-full text-sm">Nginx</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </section>

        <!-- 核心功能 -->
        <section id="core-features" class="mb-16">
          <h2 class="text-3xl font-bold mb-8 text-gray-800 border-b-2 border-blue-500 pb-2">✨ 核心功能</h2>
          <div class="grid md:grid-cols-2 gap-8">
            <div class="tech-card p-6 rounded-xl shadow-lg">
              <h3 class="text-xl font-semibold mb-4 text-gray-800">表格解析</h3>
              <ul class="space-y-2 text-gray-600">
                <li>• 支持图片、PDF、Excel等多格式表格上传</li>
                <li>• 自动识别表头、合并单元格、嵌套结构</li>
                <li>• 结构化输出为JSON/Markdown/LaTeX</li>
              </ul>
            </div>
            <div class="tech-card p-6 rounded-xl shadow-lg">
              <h3 class="text-xl font-semibold mb-4 text-gray-800">智能问答</h3>
              <ul class="space-y-2 text-gray-600">
                <li>• 支持自然语言提问，自动理解表格内容</li>
                <li>• 多轮对话，支持上下文追踪</li>
                <li>• 置信度评分与推理过程展示</li>
              </ul>
            </div>
          </div>
        </section>

        <!-- 解析引擎 -->
        <section id="parsing-engine" class="mb-16">
          <h2 class="text-3xl font-bold mb-8 text-gray-800 border-b-2 border-blue-500 pb-2">🧩 解析引擎</h2>
          <div class="tech-card p-8 rounded-xl shadow-lg">
            <h3 class="text-xl font-semibold mb-6 text-gray-800">技术原理</h3>
            <ul class="space-y-2 text-gray-600">
              <li>• 基于深度学习的视觉模型，融合OCR与表格结构识别</li>
              <li>• 多模态特征提取，提升复杂表格解析能力</li>
              <li>• LaTeX/Markdown/Excel多格式输出</li>
            </ul>
          </div>
        </section>

        <!-- 智能分析 -->
        <section id="ai-analysis" class="mb-16">
          <h2 class="text-3xl font-bold mb-8 text-gray-800 border-b-2 border-blue-500 pb-2">🤖 智能分析</h2>
          <div class="tech-card p-8 rounded-xl shadow-lg">
            <h3 class="text-xl font-semibold mb-6 text-gray-800">AI问答能力</h3>
            <ul class="space-y-2 text-gray-600">
              <li>• 支持表格内容的自动摘要、趋势分析</li>
              <li>• 复杂计算、公式推理、异常检测</li>
              <li>• 多轮对话与上下文理解</li>
            </ul>
          </div>
        </section>

        <!-- API接口 -->
        <section id="api-reference" class="mb-16">
          <h2 class="text-3xl font-bold mb-8 text-gray-800 border-b-2 border-blue-500 pb-2">🔗 API接口</h2>
          <div class="tech-card p-8 rounded-xl shadow-lg">
            <h3 class="text-xl font-semibold mb-6 text-gray-800">Python 接口示例</h3>
            <pre class="language-python"><code>pip install sparktab-python

from sparktab import SparkTabClient

client = SparkTabClient(
    base_url="https://api.sparktab.com",
    api_key="your_api_key"
)

result = client.parse_table("table.png")
answer = client.ask_question("表格的平均值是多少？")

print(f"答案: {answer.content}")
print(f"置信度: {answer.confidence}")
</code></pre>
            <h3 class="text-xl font-semibold mb-6 text-gray-800 mt-8">JS 接口示例</h3>
            <pre class="language-js"><code>npm install @sparktab/client

import { SparkTabClient } from '@sparktab/client';

const client = new SparkTabClient({
  baseURL: 'https://api.sparktab.com',
  apiKey: 'your_api_key'
});

const result = await client.parseTable('table.png');
const answer = await client.askQuestion('表格的平均值是多少？');

console.log('答案:', answer.content);
console.log('推理过程:', answer.reasoning);
</code></pre>
          </div>
        </section>

        <!-- 性能指标 -->
        <section id="performance" class="mb-16">
          <h2 class="text-3xl font-bold mb-8 text-gray-800 border-b-2 border-blue-500 pb-2">📈 性能指标</h2>
          <div class="tech-card p-8 rounded-xl shadow-lg">
            <ul class="space-y-2 text-gray-600">
              <li>• 表格解析准确率：<span class="font-bold text-blue-600">96.8%</span></li>
              <li>• 平均响应时间：<span class="font-bold text-blue-600">2.7秒</span></li>
              <li>• 支持最大表格尺寸：<span class="font-bold text-blue-600">A3</span></li>
              <li>• 并发处理能力：<span class="font-bold text-blue-600">1000+ QPS</span></li>
            </ul>
          </div>
        </section>

        <!-- 部署说明 -->
        <section id="deployment" class="mb-16">
          <h2 class="text-3xl font-bold mb-8 text-gray-800 border-b-2 border-blue-500 pb-2">🚚 部署说明</h2>
          <div class="tech-card p-8 rounded-xl shadow-lg">
            <h3 class="text-xl font-semibold mb-6 text-gray-800">Docker Compose 示例</h3>
            <pre class="language-yaml"><code>version: '3.8'
services:
  sparktab-app:
    image: sparktab/app:latest
    ports:
      - "8080:8080"
    environment:
      - APP_ENV=production
      - SPARK_API_KEY=your_spark_api_key
      - DATABASE_URL=postgresql://user:pass@host:5432/db
      - REDIS_URL=redis://redis:6379/0
      - UPLOAD_PATH=/app/uploads
      - MAX_FILE_SIZE=10485760
      - ALLOWED_EXTENSIONS=png,jpg,jpeg,pdf
      - SECRET_KEY=your_secret_key
      - JWT_EXPIRE_HOURS=24
      - CORS_ORIGINS=https://your-domain.com
    volumes:
      - ./uploads:/app/uploads
      - ./logs:/app/logs
  sparktab-db:
    image: postgres:13
    environment:
      - POSTGRES_DB=db
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
    volumes:
      - ./pgdata:/var/lib/postgresql/data
  sparktab-redis:
    image: redis:6
    volumes:
      - ./redisdata:/data
</code></pre>
          </div>
        </section>

        <!-- 故障排除 -->
        <section id="troubleshooting" class="mb-16">
          <h2 class="text-3xl font-bold mb-8 text-gray-800 border-b-2 border-blue-500 pb-2">🛠️ 故障排除</h2>
          <div class="tech-card p-8 rounded-xl shadow-lg">
            <ul class="space-y-2 text-gray-600">
              <li>• <strong>表格图片无法上传：</strong> 检查文件格式和大小限制</li>
              <li>• <strong>API请求失败：</strong> 检查API Key和网络连接</li>
              <li>• <strong>解析结果异常：</strong> 提供原始图片和日志，联系技术支持</li>
              <li>• <strong>性能瓶颈：</strong> 增加服务器资源或优化数据库配置</li>
            </ul>
          </div>
        </section>

        <!-- 结尾 -->
        <footer class="text-center py-8 text-gray-500">
          SparkTab © 2025 | 技术支持：fanmeiya
        </footer>

        <!-- ...existing code... -->
      </div>
    </main>

  </div>
</template>

<script>
export default {
  name: 'TechDoc',
  data() {
    return {
      sidebarOpen: false
    }
  },
  methods: {
    toggleSidebar() {
      this.sidebarOpen = !this.sidebarOpen
    },
    scrollToSection(target) {
      const element = document.querySelector(target)
      if (element) {
        element.scrollIntoView({
          behavior: 'smooth',
          block: 'start'
        })
        
        if (window.innerWidth <= 768) {
          this.sidebarOpen = false
        }
      }
    }
  },
  mounted() {
    // 高亮当前导航项
    const observerOptions = {
      root: null,
      rootMargin: '-20% 0px -70% 0px',
      threshold: 0
    }

    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const id = entry.target.id
          const navLinks = document.querySelectorAll('.sidebar a')
          navLinks.forEach(link => link.classList.remove('active'))
          const activeLink = document.querySelector(`.sidebar a[href="#${id}"]`)
          if (activeLink) {
            activeLink.classList.add('active')
          }
        }
      })
    }, observerOptions)

    // 观察所有section
    document.querySelectorAll('section[id]').forEach(section => {
      observer.observe(section)
    })
  }
}
</script>

<style scoped>
.gradient-bg {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.tech-card {
  transition: all 0.3s ease;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(10px);
}

.tech-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 20px 40px rgba(0,0,0,0.1);
}

.sidebar {
  background: linear-gradient(180deg, #2d3748 0%, #1a202c 100%);
}

.sidebar a {
  transition: all 0.2s ease;
  border-left: 3px solid transparent;
}

.sidebar a:hover, 
.sidebar a.active {
  background-color: rgba(255, 255, 255, 0.1);
  border-left-color: #63b3ed;
  transform: translateX(5px);
}

.status-badge {
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: bold;
}

.status-stable { 
  background: #c6f6d5; 
  color: #22543d; 
}

.status-beta { 
  background: #fefcbf; 
  color: #744210; 
}

.status-experimental { 
  background: #fed7d7; 
  color: #742a2a; 
}

.sidebar-toggle {
  display: none;
}

@media (max-width: 768px) {
  .sidebar {
    transform: translateX(-100%);
    position: fixed;
    z-index: 50;
    height: 100vh;
    transition: transform 0.3s ease;
  }
  
  .sidebar.open {
    transform: translateX(0);
  }
  
  .sidebar-toggle {
    display: block;
  }
  
  .main-content {
    margin-left: 0 !important;
  }
}
</style>