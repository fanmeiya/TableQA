<template>
  <!-- 主容器采用明亮的渐变背景和深色文字，营造简洁清新的氛围 -->
  <div class="h-screen bg-gradient-to-br from-white via-sky-50 to-blue-50 text-gray-800 flex flex-col">
    <!-- 顶部导航栏：使用紫色到蓝色的渐变，配以阴影提升层次感 -->
    <header class="flex items-center justify-between px-6 py-4 bg-gradient-to-r from-indigo-500 via-blue-400 to-cyan-400 text-white shadow-lg">
      <div class="flex items-center space-x-3">
        <img src="../assets/logo.png" alt="SparkTab logo" class="w-10 h-10 rounded-md shadow-md">
        <span class="font-semibold text-2xl">SparkTab</span>
      </div>
      <div class="flex items-center space-x-2">
        <button class="text-sm bg-gradient-to-r from-indigo-500 via-blue-400 to-cyan-400 text-white px-3 py-1 rounded-md shadow hover:from-indigo-600 hover:to-blue-500 transition-colors" @click="showProfile">个人中心</button>
      </div>

    <!-- 个人信息弹窗 -->
    <div v-if="profileDialog" class="fixed inset-0 z-50 flex items-center justify-center bg-black bg-opacity-30">
      <div class="bg-white rounded-lg shadow-lg p-6 min-w-[300px] max-w-[90vw]">
        <h3 class="text-lg font-semibold mb-3 text-gray-800">个人信息</h3>
        <div v-if="profileLoading" class="text-gray-500">加载中...</div>
        <div v-else-if="profileError" class="text-red-500">{{ profileError }}</div>
        <div v-else-if="profileInfo">
          <div class="mb-2"><span class="font-medium text-gray-700">用户名：</span><span class="text-blue-600 font-medium">{{ profileInfo.username }}</span></div>
          <div class="mb-2"><span class="font-medium text-gray-700">邮箱：</span><span class="text-blue-600 font-medium">{{ profileInfo.email }}</span></div>
          <div class="mb-2"><span class="font-medium text-gray-700">ID：</span><span class="text-blue-600 font-medium">{{ profileInfo.id }}</span></div>
        </div>
        <div class="mt-4 flex justify-end">
          <button class="px-4 py-2 bg-indigo-500 text-white rounded hover:bg-indigo-600" @click="profileDialog=false">关闭</button>
        </div>
      </div>
    </div>
    </header>
    <!-- 主内容区 -->
    <div class="flex flex-grow overflow-hidden">
      <!-- 左侧：上传区域，使用明亮渐变背景，文本颜色偏深，增加亲和力 -->
      <aside class="w-1/4 min-w-[260px] bg-gradient-to-b from-white to-blue-100 border-r border-gray-200 flex flex-col">
        <div class="p-4 flex flex-col flex-grow">
          <h3 class="text-lg font-semibold mb-3 text-gray-800">上传表格图片</h3>
          <!-- 拖拽/点击上传区域：使用透明紫色背景搭配虚线边框，并在拖拽时高亮 -->
          <div
            class="flex flex-col items-center justify-center border-2 border-dashed border-indigo-300 bg-indigo-50 hover:bg-indigo-100 rounded-lg h-40 text-indigo-600 cursor-pointer select-none transition-all duration-200"
            @click="triggerFileInput"
            @dragover.prevent="dragOver = true"
            @dragleave="dragOver = false"
            @drop.prevent="handleDrop"
            :class="{ 'bg-indigo-100': dragOver }"
          >
            <span class="text-center">拖拽或点击上传文件</span>
          </div>
          <input
            ref="fileInput"
            type="file"
            accept=".png,.jpg,.jpeg,.pdf"
            multiple
            class="hidden"
            @change="handleFileChange"
          >
          <div class="mt-5 flex-grow overflow-y-auto custom-scrollbar">
            <h4 class="font-medium text-gray-600 mb-2">已上传文件</h4>
            <!-- 文件列表 -->
            <div class="space-y-2">
              <div
                v-for="(file, idx) in selectedFiles"
                :key="file.name + idx"
                class="flex items-center justify-between bg-gray-100 p-2 rounded shadow-sm"
              >
                <div class="flex-1 mr-2">
                  <!-- 点击文件名触发预览 -->
                  <div
                    class="truncate text-blue-500 cursor-pointer hover:underline"
                    style="max-width: 200px;"
                    @click="previewFile(idx)"
                    :title="file.name" 
                  >
                    {{ file.name }}
                  </div>
                  <div class="text-xs" :class="{
                    'text-blue-500': processingStatus[idx] === 'processing',
                    'text-green-500': processingStatus[idx] === 'completed',
                    'text-red-500': processingStatus[idx] === 'error'
                  }">
                    <span v-if="processingStatus[idx] === 'processing'">处理中...</span>
                    <span v-else-if="processingStatus[idx] === 'completed'">处理完成</span>
                    <span v-else-if="processingStatus[idx] === 'error'">处理失败</span>
                    <span v-else>等待处理</span>
                  </div>
                </div>
                <button class="text-red-500 hover:text-red-400 transition-colors" @click="removeFile(idx)">删除</button>
              </div>
            </div>
          </div>
          <button class="mt-3 bg-gradient-to-r from-indigo-500 via-blue-400 to-cyan-400 hover:from-indigo-600 hover:to-blue-500 text-white w-full py-2 rounded-md transition-colors" @click="clearFiles">清空文件</button>
        </div>
      </aside>
      <!-- 中间：LaTeX 解析与预览区域 -->
      <main class="flex-grow flex flex-col p-6 space-y-4 overflow-hidden">
        <div class="flex items-center justify-between">
          <!-- 当存在多页 LaTeX 时显示页面选择器 -->
          <div v-if="latexPages.length > 1" class="flex items-center space-x-2">
            <label for="pageSelector" class="text-sm text-gray-600">选择页面:</label>
            <select id="pageSelector" v-model="currentPageIndex" class="border border-indigo-300 rounded-md px-2 py-1 text-sm bg-white text-gray-700 focus:outline-none focus:ring-2 focus:ring-indigo-400">
              <option v-for="(page, idx) in latexPages" :key="idx" :value="idx">页面 {{ idx + 1 }}</option>
            </select>
          </div>
          <!-- 视图切换按钮，根据当前视图高亮相应按钮 -->
          <div class="ml-auto flex space-x-2">
            <button
              :class="['px-4 py-2 rounded-md focus:outline-none transition-colors', viewMode === 'code' ? 'bg-gradient-to-r from-indigo-500 to-blue-500 text-white' : 'bg-gray-200 text-gray-700 hover:bg-gray-300']"
              @click="viewMode = 'code'"
            >LaTeX 代码</button>
            <button
              :class="['px-4 py-2 rounded-md focus:outline-none transition-colors', viewMode === 'render' ? 'bg-gradient-to-r from-indigo-500 to-blue-500 text-white' : 'bg-gray-200 text-gray-700 hover:bg-gray-300']"
              @click="viewMode = 'render'"
            >渲染</button>
          </div>
        </div>
        <!-- LaTeX 代码编辑区 - 修复滚动问题 -->
        <section v-show="viewMode === 'code'" class="flex-grow flex flex-col bg-white border border-gray-200 rounded-lg shadow-inner p-4 min-h-0">
          <textarea
            v-model="latexPages[currentPageIndex]"
            class="flex-grow w-full bg-gray-50 border border-gray-300 rounded-md p-3 resize-none font-mono text-sm text-gray-800 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-indigo-400 custom-scrollbar"
            placeholder="上传图片后将自动生成 LaTeX 代码，可编辑"
            style="min-height: 200px;"
          ></textarea>
          <div class="mt-3 grid grid-cols-3 gap-2 flex-shrink-0">
            <button class="bg-indigo-500 hover:bg-indigo-600 text-white py-2 rounded-md text-sm transition-colors" @click="exportExcel">导出 Excel</button>
            <button class="bg-indigo-500 hover:bg-indigo-600 text-white py-2 rounded-md text-sm transition-colors" @click="exportMarkdown">导出 Markdown</button>
            <button class="bg-indigo-500 hover:bg-indigo-600 text-white py-2 rounded-md text-sm transition-colors" @click="exportHtml">导出 HTML</button>
          </div>
        </section>
        <!-- LaTeX 预览区域 - 修复滚动问题 -->
        <section v-show="viewMode === 'render'" class="flex-grow flex flex-col bg-white border border-gray-200 rounded-lg shadow-inner p-4 min-h-0">
          <div ref="renderView" class="flex-grow overflow-auto custom-scrollbar text-xl text-gray-800" style="min-height: 200px;"></div>
        </section>
      </main>
      <!-- 右侧：聊天区域，采用明亮渐变风格，与整体界面协调 -->
      <aside class="w-1/4 min-w-[260px] bg-gradient-to-b from-white to-blue-100 border-l border-gray-200 flex flex-col">
        <div class="p-4 flex flex-col flex-grow min-h-0">
          <h3 class="text-lg font-semibold mb-3 text-gray-800">表格问答</h3>
          <!-- 聊天记录区域 - 修复滚动和实时显示问题 -->
          <div ref="chatContainer" class="flex-grow overflow-y-auto space-y-3 p-2 bg-gray-50 rounded-md custom-scrollbar min-h-0" style="max-height: none;">
            <div v-for="(msg, idx) in chatMessages" :key="idx" :class="msg.role === 'user' ? 'text-right' : 'text-left'">
              <!-- 用户消息 -->
              <span v-if="msg.role === 'user'" 
                class="inline-block bg-gradient-to-r from-indigo-500 via-blue-400 to-cyan-400 text-white px-3 py-1 rounded-lg">
                {{ msg.content }}
              </span>
              
              <!-- 助手消息 -->
              <div v-else class="flex flex-col">
                <!-- 思考过程 (仅在showThinking为true时显示) -->
                <div v-if="msg.thinking && msg.showThinking" 
                  class="bg-gray-100 text-gray-600 px-3 py-1 rounded-lg mb-2 text-sm italic">
                  <div class="markdown-body thinking" v-html="renderMarkdown(msg.thinking)"></div>
                </div>
                
                <!-- 答案 -->
                <div class="bg-gray-200 text-gray-800 px-3 py-1 rounded-lg">
                  <div class="markdown-body" v-html="renderMarkdown(msg.content || '')"></div>
                </div>
              </div>
            </div>
          </div>
          <!-- 聊天输入区：边框和背景呼应整体配色，发送按钮为渐变色 -->
          <div class="mt-3 flex items-center space-x-2 flex-shrink-0">
            <input
              v-model="questionInput"
              type="text"
              class="flex-grow border border-indigo-300 bg-white text-gray-800 rounded-md p-2 text-sm placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-indigo-400"
              placeholder="请输入您的问题..."
              @keypress.enter="sendMessage"
            >
            <button class="bg-gradient-to-r from-indigo-500 to-blue-500 hover:from-indigo-600 hover:to-blue-600 text-white px-4 py-2 rounded-md transition-colors" @click="sendMessage">发送</button>
          </div>
        </div>
      </aside>
    </div>

    <!-- 图片预览弹窗 -->
    <div v-if="previewDialog" class="fixed inset-0 z-50 flex items-center justify-center bg-black bg-opacity-50">
      <div class="bg-white rounded-lg shadow-lg p-6 max-w-[90vw] max-h-[90vh] overflow-auto">
        <h3 class="text-lg font-semibold mb-3 text-gray-800">图片预览</h3>
        <img :src="previewImage" alt="预览图片" class="max-w-full h-auto mx-auto" style="max-height: 80vh; max-width: 80vw;">
        <div class="mt-4 flex justify-end">
          <button class="px-4 py-2 bg-indigo-500 text-white rounded hover:bg-indigo-600" @click="closePreview">关闭</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
// 导入Markdown解析库
import { marked } from 'marked';
import DOMPurify from 'dompurify';
export default {
  name: 'TableParser',
  data() {
    return {
      dragOver: false,
      selectedFiles: [],
      renderResults: [], // 存储每个文件的渲染结果
      latexPages: [],
      processingStatus: [], // Track processing status for each file (idle, processing, completed, error)
      currentPageIndex: 0,
      viewMode: 'code',
      chatMessages: [],
      questionInput: '',
      profileDialog: false,
      profileInfo: null,
      profileLoading: false,
      profileError: '',
      previewDialog: false,
      previewImage: ''
    }
  },
    watch: {
      viewMode() {
        this.$nextTick(this.updateRenderView)
      },
      currentPageIndex() {
        this.$nextTick(this.updateRenderView)
      },
      latexPages: {
        handler() {
          this.$nextTick(this.updateRenderView)
        },
        deep: true
      }
    },
    methods: {
      renderMarkdown(text) {
        if (!text) return '';
        // 使用marked解析Markdown并用DOMPurify消毒HTML以防止XSS攻击
        return DOMPurify.sanitize(marked.parse(text));
      },
      scrollToBottom() {
        this.$nextTick(() => {
          const chatContainer = this.$refs.chatContainer;
          if (chatContainer) {
            chatContainer.scrollTop = chatContainer.scrollHeight;
          }
        });
      },
      triggerFileInput() {
        this.$refs.fileInput.click()
      },
      handleFileChange(e) {
        const files = Array.from(e.target.files)
        this.handleFiles(files)
      },
      handleDrop(e) {
        this.dragOver = false
        const files = Array.from(e.dataTransfer.files)
        this.handleFiles(files)
      },
      handleFiles(files) {
        // Store uploaded files and process them one by one
        for (const file of files) {
          if (this.selectedFiles.length < 5) {
            this.selectedFiles.push(file);
            this.uploadFileToBackend(file, this.selectedFiles.length - 1);
          }
        }
      },
      
      // Upload file to backend and process it
      // Upload file to backend and process it
      async uploadFileToBackend(file, index) {
        try {
          // Create form data to send the file
          const formData = new FormData();
          formData.append('file', file);
          
          // Show loading state
          this.$set(this.processingStatus, index, 'processing');
          this.$set(this.latexPages, index, 'Processing...');
          
          // 清空可能存在的渲染结果
          if (!this.renderResults) this.renderResults = [];
          this.$set(this.renderResults, index, null);
          
          // Send to backend API
          const response = await fetch('/api/image2latex', {
            method: 'POST',
            body: formData
          });
          
          if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.detail || 'Failed to process image');
          }
          
          // Parse the response
          const data = await response.json();
          
          // Update LaTeX for this file index
          this.$set(this.latexPages, index, data.text);
          this.$set(this.processingStatus, index, 'completed');
          
          // 保存渲染结果（API返回了image字段）
          if (data.image) {
            // 后端返回的image字段是相对于/images的路径
            // 存储完整的路径，以便后续渲染
            let imagePath = data.image;
            
            // 如果不是绝对路径，添加/images前缀确保能正确访问
            if (!imagePath.startsWith('/') && !imagePath.startsWith('http')) {
              imagePath = '/images/' + imagePath;
            }
            
            console.log("Saving image path:", imagePath); // 调试用
            this.$set(this.renderResults, index, imagePath);
          }
          
          // If this is the first image, set currentPageIndex to 0
          if (index === 0) {
            this.currentPageIndex = 0;
          }
        } catch (error) {
          console.error('Error uploading image:', error);
          // Set error message in latexPages
          this.$set(this.latexPages, index, `Error: ${error.message || 'Failed to process image'}`);
          this.$set(this.processingStatus, index, 'error');
        }
      },
      removeFile(idx) {
        // Remove file from arrays
        this.selectedFiles.splice(idx, 1);
        this.latexPages.splice(idx, 1);
        this.processingStatus.splice(idx, 1);
        
        // Adjust current page index if needed
        if (this.latexPages.length === 0) {
          this.currentPageIndex = 0;
        } else if (this.currentPageIndex >= this.latexPages.length) {
          this.currentPageIndex = this.latexPages.length - 1;
        }
      },
    clearFiles() {
      this.selectedFiles = []
      this.latexPages = []
      this.processingStatus = []
      this.currentPageIndex = 0
    },
    exportExcel() {
      this.exportTable('excel');
    },
    exportMarkdown() {
      this.exportTable('markdown');
    },
    exportHtml() {
      this.exportTable('html');
    },
    async exportTable(format) {
      // 获取当前的LaTeX内容
      const latex = this.latexPages[this.currentPageIndex];
      if (!latex || latex === 'Processing...' || latex.startsWith('Error:')) {
        alert('请先上传并处理表格图片，确保LaTeX代码已生成');
        return;
      }

      try {
        // 调用API
        const response = await fetch('/api/export', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            // 如果需要授权，可以添加下面这行
            // 'Authorization': `Bearer ${this.token}`
          },
          body: JSON.stringify({
            latex: latex,
            format: format
          })
        });

        if (!response.ok) {
          const error = await response.json();
          throw new Error(error.detail || `导出失败: ${response.status}`);
        }

        const data = await response.json();
        
        // 根据不同格式处理导出内容
        if (format === 'excel') {
          // Excel是二进制数据，需要转换为Blob
          const byteCharacters = atob(data.content);
          const byteNumbers = new Array(byteCharacters.length);
          for (let i = 0; i < byteCharacters.length; i++) {
            byteNumbers[i] = byteCharacters.charCodeAt(i);
          }
          const byteArray = new Uint8Array(byteNumbers);
          const blob = new Blob([byteArray], {type: data.content_type});
          
          this.downloadBlob(blob, data.filename);
        } else {
          // Markdown和HTML是文本格式，直接下载
          this.downloadFile(data.content, data.filename, data.content_type);
        }
        
      } catch (error) {
        console.error('导出表格失败:', error);
        alert(`导出失败: ${error.message}`);
      }
    },
    // 下载二进制文件
    downloadBlob(blob, filename) {
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.style.display = 'none';
      a.href = url;
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      
      // 清理URL对象
      setTimeout(() => {
        document.body.removeChild(a);
        window.URL.revokeObjectURL(url);
      }, 100);
    },
    // 下载文本文件
    downloadFile(content, filename, contentType) {
      const blob = new Blob([content], { type: contentType });
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.style.display = 'none';
      a.href = url;
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      
      // 清理URL对象
      setTimeout(() => {
        document.body.removeChild(a);
        window.URL.revokeObjectURL(url);
      }, 100);
    },
    updateRenderView() {
      if (this.viewMode !== 'render') return
      
      const renderView = this.$refs.renderView
      if (!renderView) return
      
      renderView.innerHTML = ''
      
      // 获取当前页面索引
      const index = this.currentPageIndex
      
      // 如果有保存的渲染结果，直接使用
      if (this.renderResults && this.renderResults[index]) {
        const containerDiv = document.createElement('div')
        containerDiv.className = 'latex-render-container'
        
        let imagePath = this.renderResults[index];
        
        // 处理相对路径，转换为完整URL
        if (imagePath && typeof imagePath === 'string') {
          // 如果路径不是以http开头，且不是data:开头的base64
          if (!imagePath.startsWith('http') && !imagePath.startsWith('data:')) {
            // 确保路径格式正确
            if (!imagePath.startsWith('/')) {
              imagePath = '/' + imagePath;
            }
            
            // 获取当前API的基础URL (后端根路径)
            const baseUrl = "http://121.48.163.143:8611";  // 例如 http://localhost:3000
            
            // 使用后端提供的图片路径
            imagePath = baseUrl + imagePath;
          }
        }
        
        console.log("Rendering image from:", imagePath); // 调试用
        
        // 创建图片元素
        const img = document.createElement('img')
        img.src = imagePath
        img.alt = 'LaTeX渲染'
        img.className = 'mx-auto max-w-full h-auto'
        img.style.maxHeight = '80vh';
        
        // 添加加载错误处理
        img.onerror = () => {
          console.error('Failed to load image:', imagePath);
          img.style.display = 'none';
          
          const errorDiv = document.createElement('div');
          errorDiv.className = 'text-center p-4 text-red-500';
          errorDiv.innerHTML = `
            <p>图片加载失败</p>
            <p class="text-sm text-gray-500 mt-2">路径: ${imagePath}</p>
            <button class="mt-2 px-3 py-1 bg-blue-500 text-white rounded hover:bg-blue-600" onclick="window.open('${imagePath}', '_blank')">
              直接打开图片
            </button>
          `;
          containerDiv.appendChild(errorDiv);
        };
        
        containerDiv.appendChild(img);
        renderView.appendChild(containerDiv);
      } else {
        // 没有保存的渲染结果，尝试使用MathJax渲染
        const latex = this.latexPages[index]
        
        if (!latex || latex === 'Processing...' || latex.startsWith('Error:')) {
          const statusElement = document.createElement('div')
          statusElement.className = 'text-center p-4 text-gray-600'
          statusElement.textContent = latex || '无内容可渲染'
          renderView.appendChild(statusElement)
          return
        }
        
        // 使用MathJax渲染
        this.renderWithMathJax(latex, renderView)
      }
    },

    // 添加一个辅助方法用于MathJax渲染
    renderWithMathJax(latex, container) {
      const span = document.createElement('span')
      span.textContent = latex
      container.appendChild(span)
      
      // 如果有MathJax可用，调用它进行渲染
      if (window.MathJax && window.MathJax.typesetPromise) {
        window.MathJax.typesetPromise([span])
      }
    },
    async sendMessage() {
      const content = this.questionInput.trim();
      if (!content) return;

      const latex = this.latexPages[this.currentPageIndex];
      if (!latex) {
        alert('请先上传并处理表格图片');
        return;
      }

      // 用户消息
      this.chatMessages.push({ role: 'user', content });
      this.questionInput = '';

      // 预置助手消息（思考中）
      const assistantIndex = this.chatMessages.length;
      this.chatMessages.push({
        role: 'assistant',
        content: '',
        thinking: '思考中...',
        showThinking: true
      });
      this.scrollToBottom();

      try {
        const response = await fetch('/api/query-stream', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Accept': 'text/event-stream' // 重要：告诉服务器我们要SSE
          },
          body: JSON.stringify({ latex, query: content })
        });
        if (!response.ok || !response.body) {
          throw new Error(`HTTP ${response.status}`);
        }

        const reader = response.body.getReader();
        const decoder = new TextDecoder('utf-8');
        let buffer = '';

        // eslint-disable-next-line no-constant-condition
        while (true) {
          const { done, value } = await reader.read();
          if (done) break;

          buffer += decoder.decode(value, { stream: true });

          // 一个SSE事件以两个换行结尾
          let sepIndex;
          while ((sepIndex = buffer.indexOf('\n\n')) !== -1) {
              const rawEvent = buffer.slice(0, sepIndex).trim();
              buffer = buffer.slice(sepIndex + 2);

              console.log('收到原始事件:', rawEvent); // 调试：确认收到的事件

              if (!rawEvent.startsWith('data:')) continue;

              const payload = rawEvent.slice(5).trim();
              console.log('解析后的 payload:', payload); // 调试：确认 payload

              if (!payload) continue;

              try {
              // 检查payload是否包含嵌套的data前缀
              let dataToProcess = payload;

              const data = JSON.parse(dataToProcess);
              console.log('解析后的数据:', data); 
              
              // 增量包
              if (data.type === 'delta') {
                if (data.think) {
                  console.log('处理 think:', data.think);
                  const currentThinking = this.chatMessages[assistantIndex].thinking || '';
                  const newThinking = currentThinking === '思考中...' ? data.think : currentThinking + data.think;
                  console.log('更新 thinking 为:', newThinking);
                  this.$set(this.chatMessages[assistantIndex], 'thinking', newThinking);
                }
                
                if (data.answer) {
                  const currentContent = this.chatMessages[assistantIndex].content || '';
                  this.$set(
                    this.chatMessages[assistantIndex],
                    'content',
                    currentContent + (data.answer || '')
                  );
                }
                
                // 强制触发Vue的响应式更新
                this.$forceUpdate();
                this.scrollToBottom();
              }
              
              // 完成包
              if (data.type === 'completion' || data.completed === true) {
                this.$set(this.chatMessages[assistantIndex], 'showThinking', false);
                this.$forceUpdate();
              }
            } catch (e) {
              console.error('解析SSE数据失败:', e, payload);
            }
          }
        }

        // 流自然结束也隐藏思考
        this.$set(this.chatMessages[assistantIndex], 'showThinking', false);
        this.$forceUpdate();
        this.scrollToBottom()
      } catch (error) {
        console.error('流式请求出错:', error);
        this.$set(this.chatMessages[assistantIndex], 'content', `抱歉，连接出现问题，请稍后重试。`);
        this.$set(this.chatMessages[assistantIndex], 'showThinking', false);
        this.$forceUpdate();
        this.scrollToBottom()
      }
    },
    async showProfile() {
      this.profileDialog = true;
      this.profileLoading = true;
      this.profileError = '';
      this.profileInfo = null;
      
      // 首先尝试从localStorage获取用户信息（更快，不需要请求API）
      const cachedUserInfo = localStorage.getItem('user_info');
      if (cachedUserInfo) {
        try {
          this.profileInfo = JSON.parse(cachedUserInfo);
          this.profileLoading = false;
          return;
        } catch (e) {
          // JSON解析失败，继续使用API
          console.log('缓存的用户信息解析失败，将通过API获取');
        }
      }
      
      try {
        // 获取token（假设已存储在localStorage）
        const token = localStorage.getItem('access_token');
        if (!token) {
          this.profileError = '未登录或缺少令牌';
          this.profileLoading = false;
          return;
        }
        const res = await fetch('/api/profile', {
          method: 'GET',
          headers: {
            'Authorization': 'Bearer ' + token
          }
        });
        if (!res.ok) {
          const err = await res.json();
          this.profileError = err.detail || '获取信息失败';
          this.profileLoading = false;
          return;
        }
        const data = await res.json();
        this.profileInfo = data.user_info || data;
        // 更新localStorage中的用户信息
        localStorage.setItem('user_info', JSON.stringify(this.profileInfo));
        this.profileLoading = false;
      } catch (e) {
        this.profileError = '网络错误或服务器异常';
        this.profileLoading = false;
      }
    },
    previewFile(index) {
      // 设置预览图片路径并打开对话框
      const file = this.selectedFiles[index];
      if (file) {
        this.previewImage = URL.createObjectURL(file);
        this.previewDialog = true;
      }
    },
    closePreview() {
      if (this.previewImage) {
      URL.revokeObjectURL(this.previewImage); // 释放 URL
      this.previewImage = '';
      }
      this.previewDialog = false;
    }
  },
  mounted() {
    // 初始化聊天
    this.chatMessages = [
      { role: 'assistant', content: '您好，有什么可以帮您分析的表格？上传表格图片后即可开始问答。' }
    ];
    
    // 初始化数据
    this.processingStatus = [];
    this.latexPages = [];
    
    // 初始渲染 LaTeX
    this.updateRenderView();
  }
}
</script>

<style scoped>
/* 自定义滚动条样式：更适合暗色背景 */
.custom-scrollbar::-webkit-scrollbar {
  width: 6px;
  height: 6px;
}
/* 针对明亮背景的滚动条：使用更深的滚动条颜色提高可见度 */
.custom-scrollbar::-webkit-scrollbar-thumb {
  background-color: rgba(0, 0, 0, 0.2);
  border-radius: 3px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background-color: rgba(0, 0, 0, 0.05);
}
/* 图片预览弹窗样式 */
img {
  max-width: 80vw; /* 图片最大宽度为浏览器窗口的80% */
  max-height: 80vh; 
}

div[max-w] {
  overflow: auto; /* 如果内容超出容器，允许滚动 */
}
</style>