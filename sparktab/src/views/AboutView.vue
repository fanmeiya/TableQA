<template>
  <div class="about p-8 bg-gray-50 text-gray-800">
    <!-- 标题 -->
    <h1 class="text-3xl font-bold text-center mb-6 text-blue-700">关于我们 · 未来媒体实验室</h1>

    <!-- 实验室介绍 -->
    <section class="mb-10">
      <h2 class="text-2xl font-semibold mb-3">教育价值</h2>
      <p class="leading-relaxed mb-2">
        未来媒体实验室依托电子科技大学<strong>计算机科学与工程学院（网络空间安全学院）</strong>，
        以服务国家重大战略需求为导向，扎根西部大地，推动人工智能领域关键核心技术攻关与创新，
        推动相关研究成果的转化与落地，赋能千行百业。为实现中华民族伟大复兴中国梦贡献“成电力量”。
      </p>
      <ul class="list-disc pl-6 space-y-1">
        <li>国家级人才 <strong>40余人</strong>，包括海内外院士、ACM/IEEE/OSA Fellow 等。</li>
        <li>长期从事 <strong class="text-blue-600">人工智能</strong> 和 <strong class="text-green-600">大模型</strong> 研究，在顶级会议与期刊上发表论文 <strong>1000余篇</strong>，获国家级、省部级奖项 <strong>10余项</strong>。</li>
        <li>承担国家重点研发计划、973子项、863重点项目、国家自然科学基金等高水平国家项目 <strong>120多项</strong>。</li>
      </ul>
    </section>

    <!-- 团队介绍 -->
    <section class="mb-10">
      <h2 class="text-2xl font-semibold mb-3">团队介绍</h2>
      <p class="italic mb-6">青，取之于蓝而胜于蓝；冰，水为之而寒于水。</p>

      <!-- 导师 -->
      <div class="bg-white shadow-md rounded-xl p-6 mb-8">
        <h3 class="text-xl font-bold text-blue-700 mb-2">导师介绍</h3>
        <div class="flex items-center space-x-6">
          <!-- <img src="../assets/wangpeng.jpg" alt="王鹏" class="w-28 h-28 rounded-lg shadow-md"> -->
          <div>
            <p><strong>王鹏 教授</strong></p>
            <p>电子科技大学教授，海外优青</p>
            <p>研究方向：计算机视觉、人工智能、多模态</p>
          </div>
        </div>
      </div>

      <!-- 学生团队 -->
      <h3 class="text-xl font-bold text-blue-700 mb-4">核心成员</h3>
      <div class="grid grid-cols-2 md:grid-cols-3 gap-6">
        <div class="bg-white shadow rounded-lg p-4 text-center">
          <!-- <img src="../assets/suimeiwei.jpg" alt="樊美娓" class="w-20 h-20 rounded-full mx-auto mb-2"> -->
          <p class="font-semibold">樊美娅</p>
          <p class="text-sm text-gray-600">组长 · 项目架构与协助</p>
        </div>
        <div class="bg-white shadow rounded-lg p-4 text-center">
          <!-- <img src="../assets/lingjun.jpg" alt="凌俊" class="w-20 h-20 rounded-full mx-auto mb-2"> -->
          <p class="font-semibold">凌俊</p>
          <p class="text-sm text-gray-600">核心模型训练</p>
        </div>
        <div class="bg-white shadow rounded-lg p-4 text-center">
          <!-- <img src="../assets/yangyubin.jpg" alt="羊毅铂" class="w-20 h-20 rounded-full mx-auto mb-2"> -->
          <p class="font-semibold">羊叙铮</p>
          <p class="text-sm text-gray-600">模型部署与后端开发</p>
        </div>
        <div class="bg-white shadow rounded-lg p-4 text-center">
          <!-- <img src="../assets/hejiajing.jpg" alt="贺佳婧" class="w-20 h-20 rounded-full mx-auto mb-2"> -->
          <p class="font-semibold">贺佳婕</p>
          <p class="text-sm text-gray-600">前端开发</p>
        </div>
        <div class="bg-white shadow rounded-lg p-4 text-center">
          <!-- <img src="../assets/zhouwei.jpg" alt="周炜" class="w-20 h-20 rounded-full mx-auto mb-2"> -->
          <p class="font-semibold">周彬</p>
          <p class="text-sm text-gray-600">后端开发</p>
        </div>
        <div class="bg-white shadow rounded-lg p-4 text-center">
          <!-- <img src="../assets/duxinze.jpg" alt="杜欣泽" class="w-20 h-20 rounded-full mx-auto mb-2"> -->
          <p class="font-semibold">杜欣泽</p>
          <p class="text-sm text-gray-600">多方面协助与测试</p>
        </div>
      </div>
    </section>

    <!-- 荣誉展示 -->
    <!-- <section> -->
      <!-- <h2 class="text-2xl font-semibold mb-3">团队荣誉</h2> -->
      <!-- <p class="leading-relaxed mb-4"> -->
        <!-- 团队多次在国际顶级会议上获得 <strong>Best Paper Award、Best Student Paper、世界顶级论文奖提名</strong> 等重要荣誉。 -->
      <!-- </p> -->
      <!-- <div class="grid grid-cols-2 md:grid-cols-4 gap-4"> -->
        <!-- <img src="../assets/award1.jpg" alt="Award" class="rounded shadow"> -->
        <!-- <img src="../assets/award2.jpg" alt="Award" class="rounded shadow"> -->
        <!-- <img src="../assets/award3.jpg" alt="Award" class="rounded shadow"> -->
        <!-- <img src="../assets/award4.jpg" alt="Award" class="rounded shadow"> -->
      <!-- </div> -->
    <!-- </section> -->
  </div>
</template>

<script>
export default {
  name: "AboutUs"
}
</script>

<style scoped>
.about {
  font-family: "Microsoft YaHei", sans-serif;
}
</style>
