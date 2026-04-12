<template>
  <!-- 应用根组件 -->
  <div id="app">
    <!-- 路由视图，用于显示不同页面的内容 -->
    <router-view />
  </div>
</template>

<script setup>
// 这里可以添加应用级别的逻辑
</script>

<style>
/* 全局样式 */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

html,
body {
  width: 100%;
  height: 100%;
  font-family: 'Microsoft YaHei', sans-serif;
  background-color: #f5f7fa;
}

#app {
  width: 100%;
  height: 100%;
}
</style>
