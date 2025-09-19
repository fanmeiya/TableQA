<template>
  <div class="home-container">

    <!-- 第一屏：星空英雄区 -->
    <section id="hero" class="hero-section">
      <!-- 星星容器 -->
      <div class="stars-container" ref="starsContainer"></div>
      
      <!-- 主要内容 -->
      <div class="hero-content">
        <div class="hero-text">
          <h1 class="hero-title">SparkTab</h1>
          <p class="hero-subtitle">非结构化表格智能解析与问答平台</p>
          <div class="typewriter-container">
            <span class="typewriter-text">{{ typedText }}</span>
            <span class="cursor">|</span>
          </div>
        </div>
        
        <div class="hero-actions">
          <button class="btn btn-primary" @click="openAuthModal">
            <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z" />
            </svg>
            立即体验
          </button>
          <a href="#features" @click="scrollTo('#features')" class="btn btn-secondary">
            <svg class="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 14l-7 7m0 0l-7-7m7 7V3" />
            </svg>
            了解更多
          </a>
        </div>
        
        <!-- 快速统计 -->
        <div class="hero-stats">
          <div class="stat animate-on-scroll" :style="{'animation-delay': '0.2s'}">
            <div class="stat-number">96.8%</div>
            <div class="stat-label fade-in" :style="{'animation-delay': '0.4s'}">解析精度</div>
          </div>
          <div class="stat animate-on-scroll" :style="{'animation-delay': '0.4s'}">
            <div class="stat-number">小于 3s</div>
            <div class="stat-label fade-in" :style="{'animation-delay': '0.6s'}">响应时间</div>
          </div>
          <div class="stat animate-on-scroll" :style="{'animation-delay': '0.6s'}">
            <div class="stat-number">10K+</div>
            <div class="stat-label fade-in" :style="{'animation-delay': '0.8s'}">用户信赖</div>
          </div>
        </div>
      </div>

      <!-- 下滑提示 -->
      <div class="scroll-indicator">
        <div class="scroll-arrow">
          <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 14l-7 7m0 0l-7-7m7 7V3" />
          </svg>
        </div>
        <span class="scroll-text">向下滑动探索更多</span>
      </div>
    </section>

    <!-- 第二屏：核心功能 -->
    <section id="features" class="section features-section">
      <div class="container">
        <div class="section-header">
          <h2 class="section-title">核心功能</h2>
          <p class="section-subtitle">强大的AI驱动表格处理能力</p>
        </div>
        
        <div class="features-grid">
          <div class="feature-card animate-on-scroll" v-for="(feature, index) in features" :key="feature.id"
               :style="{'animation-delay': index * 0.2 + 's'}">
            <div class="feature-icon" :style="{'animation-delay': (index * 0.2 + 0.3) + 's'}">{{ feature.icon }}</div>
            <h3 class="feature-title fade-in" :style="{'animation-delay': (index * 0.2 + 0.5) + 's'}">{{ feature.title }}</h3>
            <p class="feature-description fade-in" :style="{'animation-delay': (index * 0.2 + 0.7) + 's'}">{{ feature.description }}</p>
            <div class="feature-tags">
              <span v-for="(tag, tagIndex) in feature.tags" :key="tag" class="tag"
                    :style="{'animation-delay': (index * 0.1 + tagIndex * 0.1 + 0.9) + 's'}">{{ tag }}</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 第三屏：实时演示 -->
    <section id="demo" class="section demo-section">
      <div class="container">
        <div class="section-header">
          <h2 class="section-title">实时演示</h2>
          <p class="section-subtitle">看看SparkTab如何处理复杂表格</p>
        </div>
        
        <div class="demo-container">
          <div class="demo-left">
            <div class="table-image-area">
              <img src="@/assets/表格.png" alt="表格案例" class="table-demo-img" />
              <p class="table-img-caption">表格图片案例</p>
            </div>
          </div>
          <div class="demo-right">
            <div class="chat-preview">
              <div class="chat-header">
                <span class="chat-title">智能问答预览</span>
              </div>
              <div class="chat-messages">
                <div class="message user-message" key="question">
                  {{ qaPairs[qaIndex].question }}
                </div>
                <div class="message ai-message" key="answer">
                  {{ qaPairs[qaIndex].answer }}
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 第四屏：使用流程 -->
    <section id="process" class="section process-section">
      <div class="container">
        <div class="section-header">
          <h2 class="section-title">使用流程</h2>
          <p class="section-subtitle">四步即可完成表格智能分析</p>
        </div>
        
        <div class="process-steps">
          <div class="step animate-on-scroll" v-for="(step, index) in processSteps" :key="step.id"
               :style="{'animation-delay': index * 0.3 + 's'}">
            <div class="step-number bounce-in" :style="{'animation-delay': (index * 0.3 + 0.2) + 's'}">{{ index + 1 }}</div>
            <div class="step-content">
              <h3 class="step-title slide-in-left" :style="{'animation-delay': (index * 0.3 + 0.4) + 's'}">{{ step.title }}</h3>
              <p class="step-description fade-in" :style="{'animation-delay': (index * 0.3 + 0.6) + 's'}">{{ step.description }}</p>
            </div>
            <div class="step-icon slide-in-right" :style="{'animation-delay': (index * 0.3 + 0.8) + 's'}">{{ step.icon }}</div>
          </div>
        </div>
        
        <div class="cta-section">
          <h3 class="cta-title">准备开始了吗？</h3>
          <p class="cta-description">立即体验SparkTab的强大功能</p>
          <button class="btn btn-primary btn-large" @click="openAuthModal">
            立即开始
          </button>
    <!-- 登录/注册弹窗 -->
    <div v-if="authDialog" class="fixed inset-0 z-50 flex items-center justify-center bg-black bg-opacity-30">
      <div class="bg-white rounded-lg shadow-lg p-6 min-w-[320px] max-w-[90vw]">
        <h3 class="text-lg font-semibold mb-3 text-gray-800">登录 / 注册</h3>
        <div v-if="authError" class="text-red-500 mb-2">{{ authError }}</div>
        <div class="mb-2">
          <input v-model="authUsername" placeholder="用户名" class="w-full border rounded px-2 py-1 mb-2" />
          <input v-model="authEmail" placeholder="邮箱（注册时填写）" class="w-full border rounded px-2 py-1 mb-2" />
          <input v-model="authPassword" type="password" placeholder="密码" class="w-full border rounded px-2 py-1 mb-2" />
        </div>
        <div class="flex gap-2 mb-2">
          <button class="px-4 py-2 bg-indigo-500 text-white rounded hover:bg-indigo-600" @click="login">登录</button>
          <button class="px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600" @click="register">注册</button>
        </div>
        <div class="flex justify-end">
          <button class="px-3 py-1 text-gray-500 hover:text-gray-700" @click="authDialog=false">关闭</button>
        </div>
      </div>
    </div>
        </div>
      </div>
    </section>

    <!-- 页脚 -->
    <footer class="footer">
      <div class="container">
        <div class="footer-content">
          <div class="footer-brand">
            <h3>SparkTab</h3>
            <p>智能表格解析的未来</p>
          </div>
          <div class="footer-links">
            <div class="link-group">
              <h4>产品</h4>
              <router-link to="/table-parser">表格解析</router-link>
              <router-link to="/docs">技术文档</router-link>
            </div>
            <div class="link-group">
              <h4>支持</h4>
              <router-link to="/about">关于我们</router-link>
              <a href="mailto:support@sparktab.com">联系我们</a>
            </div>
          </div>
        </div>
        <div class="footer-bottom">
          <p>&copy; 2025 SparkTab. 保留所有权利.</p>
        </div>
      </div>
    </footer>
  </div>
</template>

<script>
export default {
  name: 'HomeView',
  data() {
    return {
      isScrolled: false,
      typedText: '',
      phrases: ['高精度表格解析', '智能深度分析', '超越 Mathpix'],
      currentPhraseIndex: 0,
      currentCharIndex: 0,
      typeTimer: null,
      eraseTimer: null,
      authDialog: false,
      authUsername: '',
      authEmail: '',
      authPassword: '',
      authError: '',
      features: [
        {
          id: 1,
          icon: '🎯',
          title: '高精度解析',
          description: '96.8%的准确率，精确识别复杂表格结构，支持跨行跨列和嵌套公式',
          tags: ['OCR', 'LaTeX', '结构识别']
        },
        {
          id: 2,
          icon: '🧠',
          title: '智能问答',
          description: '基于大模型的自然语言交互，支持复杂逻辑推理和数据分析',
          tags: ['AI问答', '逻辑推理', '数据洞察']
        },
        {
          id: 3,
          icon: '⚡',
          title: '实时处理',
          description: '响应时间小于3秒，支持批量处理，高效的异步处理架构',
          tags: ['高性能', '批量处理', '实时响应']
        },
        {
          id: 4,
          icon: '🔄',
          title: '格式转换',
          description: '一键导出为Excel、Markdown、HTML等多种格式，无损数据转换',
          tags: ['多格式', '一键导出', '数据保真']
        }
      ],
      processSteps: [
        {
          id: 1,
          title: '上传图片',
          description: '支持PNG、JPG等多种图片格式，可同时上传多张',
          icon: '📤'
        },
        {
          id: 2,
          title: 'AI解析',
          description: '智能识别表格结构，生成高质量LaTeX代码',
          icon: '🤖'
        },
        {
          id: 3,
          title: '智能问答',
          description: '自然语言提问，获得深度分析和数据洞察',
          icon: '💬'
        },
        {
          id: 4,
          title: '导出分享',
          description: '多格式导出，便于保存和分享分析结果',
          icon: '📊'
        }
      ],
      demoMessages: [
        '这个表格的平均值是多少？',
        '提取第二列的所有数值',
        '验证表格中的计算是否正确',
        '总结表格数据的主要趋势'
      ],
      qaPairs: [
        {
          question: '这个表格的平均值是多少？',
          answer: '平均值为 23.7。'
        },
        {
          question: '提取第二列的所有数值',
          answer: '第二列数值为：12, 45, 33, 5。'
        },
        {
          question: '验证表格中的计算是否正确',
          answer: '所有计算均正确，无错误。'
        },
        {
          question: '总结表格数据的主要趋势',
          answer: '数据呈现逐步增长趋势，波动较小。'
        }
      ],
      qaIndex: 0,
      qaTimer: null,
    }
  },
  methods: {
    openAuthModal() {
      this.authDialog = true;
      this.authError = '';
      this.authUsername = '';
      this.authEmail = '';
      this.authPassword = '';
    },
    async login() {
      this.authError = '';
      if (!this.authUsername || !this.authPassword) {
        this.authError = '请输入用户名和密码';
        return;
      }
      try {
        const res = await fetch('/api/login', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ username: this.authUsername, password: this.authPassword })
        });
        const data = await res.json();
        if (!res.ok) {
          this.authError = data.detail || '登录失败';
          return;
        }
        localStorage.setItem('access_token', data.access_token);
        // 同时保存用户信息，方便其他组件直接使用
        localStorage.setItem('user_info', JSON.stringify(data.user_info));
        this.authDialog = false;
        this.$router.push('/table-parser');
      } catch (e) {
        this.authError = '网络错误或服务器异常';
      }
    },
    async register() {
      this.authError = '';
      if (!this.authUsername || !this.authEmail || !this.authPassword) {
        this.authError = '请填写所有注册信息';
        return;
      }
      try {
        const res = await fetch('/api/register', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ username: this.authUsername, email: this.authEmail, password: this.authPassword })
        });
        const data = await res.json();
        if (!res.ok) {
          this.authError = data.detail || '注册失败';
          return;
        }
        localStorage.setItem('access_token', data.access_token);
        // 同时保存用户信息，方便其他组件直接使用
        localStorage.setItem('user_info', JSON.stringify(data.user_info));
        this.authDialog = false;
        this.$router.push('/table-parser');
      } catch (e) {
        this.authError = '网络错误或服务器异常';
      }
    },
    handleScroll() {
      this.isScrolled = window.scrollY > 50;
    },
    scrollTo(target) {
      const element = document.querySelector(target)
      if (element) {
        element.scrollIntoView({
          behavior: 'smooth',
          block: 'start'
        })
      }
    },
    type() {
      const phrase = this.phrases[this.currentPhraseIndex]
      if (this.currentCharIndex <= phrase.length) {
        this.typedText = phrase.slice(0, this.currentCharIndex)
        this.currentCharIndex++
        this.typeTimer = setTimeout(this.type, 100)
      } else {
        this.eraseTimer = setTimeout(this.erase, 2000)
      }
    },
    erase() {
      const phrase = this.phrases[this.currentPhraseIndex]
      if (this.currentCharIndex > 0) {
        this.typedText = phrase.slice(0, this.currentCharIndex - 1)
        this.currentCharIndex--
        this.eraseTimer = setTimeout(this.erase, 50)
      } else {
        this.currentPhraseIndex = (this.currentPhraseIndex + 1) % this.phrases.length
        this.typeTimer = setTimeout(this.type, 500)
      }
    },
    createStars() {
      const container = this.$refs.starsContainer
      if (!container) return
      
      container.innerHTML = ''
      
      // 增加星星数量，提高密度感
      for (let i = 0; i < 400; i++) {
        const star = document.createElement('div')
        
        // 根据随机值决定星星类型
        const starType = Math.random()
        if (starType > 0.96) {
          // 4% 流星 - 调整比例，增加稀缺感
          star.className = 'shooting-star'
          star.style.top = Math.random() * 60 + '%' // 更广的分布范围
          star.style.left = Math.random() * 100 + '%'
          star.style.animationDelay = (Math.random() * 20) + 's' // 增加延迟变化
          star.style.animationDuration = (0.6 + Math.random() * 1.5) + 's' // 流星速度变化更丰富
          
          // 随机流星方向和轨迹长度
          const angle = 315 + (Math.random() * 30 - 15); // 300-330度范围的角度变化
          star.style.setProperty('--angle', angle + 'deg');
          
          // 随机流星亮度
          const brightness = 0.7 + Math.random() * 0.3;
          star.style.setProperty('--brightness', brightness);
          
        } else if (starType > 0.84) {
          // 12% 脉动星 - 增加比例，提高视觉吸引力
          star.className = 'pulsing-star'
          star.style.top = Math.random() * 100 + '%'
          star.style.left = Math.random() * 100 + '%'
          star.style.animationDelay = (Math.random() * 8) + 's' // 更自然的延迟
          
          // 随机大小，更多变化
          const size = (2 + Math.random() * 3);
          star.style.width = size + 'px';
          star.style.height = size + 'px';
          
          // 随机颜色变化
          const colors = ['135, 206, 235', '176, 196, 222', '255, 255, 255', '240, 248, 255'];
          const colorIndex = Math.floor(Math.random() * colors.length);
          star.style.setProperty('--star-color', colors[colorIndex]);
          
          // 随机脉动强度
          const pulseScale = 1.2 + Math.random() * 0.8;
          star.style.setProperty('--pulse-scale', pulseScale);
          
        } else {
          // 84% 普通星星
          star.className = 'star'
          star.style.top = Math.random() * 100 + '%'
          star.style.left = Math.random() * 100 + '%'
          
          // 更多样的大小
          const size = 0.5 + Math.random() * 2.2;
          star.style.width = size + 'px';
          star.style.height = size + 'px';
          
          // 随机透明度，创造深度感
          const baseOpacity = 0.2 + Math.random() * 0.8;
          star.style.setProperty('--base-opacity', baseOpacity);
          
          // 随机闪烁速度
          const duration = 3 + Math.random() * 7;
          star.style.animationDuration = duration + 's';
          
          // 随机动画延迟，使星空更自然
          star.style.animationDelay = (Math.random() * 10) + 's'
        }
        
        container.appendChild(star)
      }
    },
    
    // 添加交叉观察器来触发各部分动画
    setupIntersectionObserver() {
      const options = {
        root: null,
        threshold: 0.1,
        rootMargin: '0px'
      }
      
      const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            entry.target.classList.add('animate-in')
            observer.unobserve(entry.target) // 元素出现后不再观察
          }
        })
      }, options)
      
      // 对所有需要动画的元素进行观察
      document.querySelectorAll('.animate-on-scroll').forEach(el => {
        observer.observe(el)
      })
    },
    startQALoop() {
      this.qaTimer = setInterval(() => {
        this.qaIndex = (this.qaIndex + 1) % this.qaPairs.length
      }, 1000)
    },
  },
  // end of methods
  mounted() {
    // 监听滚动
    window.addEventListener('scroll', this.handleScroll)
    
    // 启动打字机效果
    this.typeTimer = setTimeout(this.type, 1000)
    
    // 创建星星
    this.$nextTick(() => {
      this.createStars()
      
      // 添加交叉观察器
      this.setupIntersectionObserver()
    })
    this.startQALoop()
  },
  beforeDestroy() {
    window.removeEventListener('scroll', this.handleScroll)
    if (this.typeTimer) clearTimeout(this.typeTimer)
    if (this.eraseTimer) clearTimeout(this.eraseTimer)
    if (this.qaTimer) clearInterval(this.qaTimer)
  }
}
</script>

<style scoped>
/* 全局样式 */
.home-container {
  scroll-behavior: smooth;
}

/* 英雄区 */
.hero-section {
  height: 100vh;
  background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #334155 100%);
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

.hero-content {
  position: relative;
  z-index: 10;
  text-align: center;
  color: white;
  max-width: 800px;
  padding: 0 20px;
}

.hero-title {
  font-size: 4rem;
  font-weight: 900;
  margin-bottom: 1rem;
  background: linear-gradient(135deg, #ffffff, #e2e8f0);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.hero-subtitle {
  font-size: 1.5rem;
  margin-bottom: 2rem;
  opacity: 0.9;
}

.typewriter-container {
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 3rem;
}

.typewriter-text {
  font-size: 1.25rem;
  font-weight: 600;
  color: #60a5fa;
}

.cursor {
  animation: blink 1s infinite;
  color: #60a5fa;
  font-size: 1.25rem;
  margin-left: 2px;
}

@keyframes blink {
  0%, 50% { opacity: 1; }
  51%, 100% { opacity: 0; }
}

.hero-actions {
  display: flex;
  gap: 1rem;
  justify-content: center;
  margin-bottom: 4rem;
  flex-wrap: wrap;
}

.btn {
  display: inline-flex;
  align-items: center;
  padding: 12px 24px;
  border-radius: 30px;
  font-weight: 600;
  text-decoration: none;
  transition: all 0.3s ease;
  border: none;
  cursor: pointer;
}

.btn-primary {
  background: linear-gradient(135deg, #3b82f6, #1d4ed8);
  color: white;
}

.btn-primary:hover {
  transform: translateY(-3px);
  box-shadow: 0 15px 35px rgba(59, 130, 246, 0.4);
}

.btn-secondary {
  background: rgba(255, 255, 255, 0.1);
  color: white;
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.btn-secondary:hover {
  background: rgba(255, 255, 255, 0.2);
}

.btn-large {
  padding: 16px 32px;
  font-size: 1.125rem;
}

.hero-stats {
  display: flex;
  gap: 3rem;
  justify-content: center;
  flex-wrap: wrap;
}

.stat {
  text-align: center;
}

.stat-number {
  font-size: 2rem;
  font-weight: 900;
  color: #60a5fa;
  margin-bottom: 0.5rem;
}

.stat-label {
  font-size: 0.875rem;
  opacity: 0.7;
}

/* 滚动指示器 */
.scroll-indicator {
  position: absolute;
  bottom: 30px;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  flex-direction: column;
  align-items: center;
  color: rgba(255, 255, 255, 0.6);
  animation: bounce 2s infinite;
}

@keyframes bounce {
  0%, 20%, 50%, 80%, 100% { transform: translateX(-50%) translateY(0); }
  40% { transform: translateX(-50%) translateY(-10px); }
  60% { transform: translateX(-50%) translateY(-5px); }
}

.scroll-arrow {
  margin-bottom: 8px;
}

.scroll-text {
  font-size: 0.875rem;
}

/* 通用section样式 */
.section {
  padding: 5rem 0;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.section-header {
  text-align: center;
  margin-bottom: 4rem;
}

.section-title {
  font-size: 2.5rem;
  font-weight: 900;
  color: #1f2937;
  margin-bottom: 1rem;
}

.section-subtitle {
  font-size: 1.125rem;
  color: #6b7280;
  max-width: 600px;
  margin: 0 auto;
}

/* 功能区 */
.features-section {
  background: #f8fafc;
}

.features-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 2rem;
}

.feature-card {
  background: white;
  padding: 2rem;
  border-radius: 20px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
  text-align: center;
  transition: all 0.3s ease;
  animation: float 6s ease-in-out infinite;
}

.feature-card:hover {
  transform: translateY(-10px);
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.15);
}

.feature-icon {
  font-size: 3rem;
  margin-bottom: 1rem;
  display: inline-block;
  animation: iconPop 0.5s ease forwards;
  opacity: 0;
  transform: scale(0);
}

@keyframes iconPop {
  0% { transform: scale(0); opacity: 0; }
  70% { transform: scale(1.2); opacity: 1; }
  100% { transform: scale(1); opacity: 1; }
}

.feature-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 1rem;
}

.feature-description {
  color: #6b7280;
  margin-bottom: 1.5rem;
  line-height: 1.6;
}

.feature-tags {
  display: flex;
  gap: 0.5rem;
  justify-content: center;
  flex-wrap: wrap;
}

.tag {
  background: #e0e7ff;
  color: #3730a3;
  padding: 4px 12px;
  border-radius: 15px;
  font-size: 0.875rem;
  font-weight: 500;
  position: relative;
  overflow: hidden;
}

.tag::after {
  content: '';
  position: absolute;
  top: -50%;
  left: -50%;
  width: 200%;
  height: 200%;
  background: linear-gradient(
    to right,
    rgba(255, 255, 255, 0) 0%,
    rgba(255, 255, 255, 0.3) 50%,
    rgba(255, 255, 255, 0) 100%
  );
  transform: rotate(30deg);
  animation: shimmer 3s infinite;
}

@keyframes shimmer {
  0% { transform: translateX(-100%) rotate(30deg); }
  100% { transform: translateX(100%) rotate(30deg); }
}

/* 演示区 */
.demo-section {
  background: white;
}

.demo-container {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 4rem;
  align-items: center;
}

.demo-upload-area {
  text-align: center;
  padding: 3rem;
  border: 2px dashed #d1d5db;
  border-radius: 20px;
  background: #f9fafb;
}

.upload-placeholder {
  color: #6b7280;
}

.chat-preview {
  background: white;
  border-radius: 20px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
  overflow: hidden;
}

.chat-header {
  background: #3b82f6;
  color: white;
  padding: 1rem 1.5rem;
  font-weight: 600;
}

.chat-messages {
  padding: 1.5rem;
  height: 300px;
  overflow-y: auto;
}

.message {
  background: #f3f4f6;
  padding: 0.75rem 1rem;
  border-radius: 15px;
  margin-bottom: 0.75rem;
  animation: slideIn 0.5s ease forwards;
  opacity: 0;
  transform: translateX(20px);
}

@keyframes slideIn {
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

.ai-message {
  background: #e0e7ff;
  color: #3730a3;
}

/* 流程区 */
.process-section {
  background: #f8fafc;
}

.process-steps {
  display: grid;
  gap: 2rem;
  margin-bottom: 4rem;
  position: relative;
}

.process-steps::before {
  content: '';
  position: absolute;
  top: 30px;
  left: 40px;
  height: calc(100% - 60px);
  width: 4px;
  background: linear-gradient(to bottom, transparent, #3b82f6, transparent);
  transform: scaleY(0);
  transform-origin: top;
  animation: growLine 1.5s ease-out forwards 0.5s;
}

.step {
  display: grid;
  grid-template-columns: 80px 1fr 80px;
  gap: 2rem;
  align-items: center;
  padding: 2rem;
  background: white;
  border-radius: 20px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
  text-align: center;
}

.step-number {
  width: 60px;
  height: 60px;
  background: linear-gradient(135deg, #3b82f6, #1d4ed8);
  color: white;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.5rem;
  font-weight: 900;
}

.step-title {
  font-size: 1.25rem;
  font-weight: 700;
  color: #1f2937;
  margin-bottom: 0.5rem;
}

.step-description {
  color: #6b7280;
  line-height: 1.6;
}

.step-icon {
  font-size: 2.5rem;
  text-align: center;
}

.cta-section {
  text-align: center;
  padding: 3rem;
  background: linear-gradient(135deg, #f8fafc, #e2e8f0);
  border-radius: 30px;
}

.cta-title {
  font-size: 2rem;
  font-weight: 900;
  color: #1f2937;
  margin-bottom: 1rem;
}

.cta-description {
  font-size: 1.125rem;
  color: #6b7280;
  margin-bottom: 2rem;
}

/* 页脚 */
.footer {
  background: #1f2937;
  color: white;
  padding: 3rem 0 1rem;
}

.footer-content {
  display: grid;
  grid-template-columns: 1fr 2fr;
  gap: 3rem;
  margin-bottom: 2rem;
}

.footer-brand h3 {
  font-size: 1.5rem;
  font-weight: 700;
  margin-bottom: 0.5rem;
}

.footer-brand p {
  color: #9ca3af;
}

.footer-links {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 2rem;
}

.link-group h4 {
  font-weight: 600;
  margin-bottom: 1rem;
}

.link-group a {
  display: block;
  color: #9ca3af;
  text-decoration: none;
  margin-bottom: 0.5rem;
  transition: color 0.3s ease;
}

.link-group a:hover {
  color: white;
}

.footer-bottom {
  border-top: 1px solid #374151;
  padding-top: 2rem;
  text-align: center;
  color: #9ca3af;
}

/* 表格演示区样式 */
.table-image-area {
  text-align: center;
  padding: 2rem;
}

.table-demo-img {
  max-width: 100%;
  max-height: 260px;
  border-radius: 16px;
  box-shadow: 0 4px 20px rgba(0,0,0,0.08);
  margin-bottom: 1rem;
}

.table-img-caption {
  color: #6b7280;
  font-size: 1rem;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .hero-title {
    font-size: 2.5rem;
  }
  
  .hero-subtitle {
    font-size: 1.25rem;
  }
  
  .hero-actions {
    flex-direction: column;
    align-items: center;
  }
  
  .hero-stats {
    gap: 2rem;
  }
  
  .demo-container {
    grid-template-columns: 1fr;
    gap: 2rem;
  }
  
  .step {
    grid-template-columns: 1fr;
    text-align: center;
  }
  
  .footer-content {
    grid-template-columns: 1fr;
  }
}
</style>