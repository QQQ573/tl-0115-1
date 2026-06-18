<template>
  <el-container class="layout-container">
    <el-header class="layout-header">
      <div class="header-title">
        <el-icon size="28"><User /></el-icon>
        <span>学员档案管理系统</span>
      </div>
    </el-header>
    <el-container>
      <el-aside width="200px" class="layout-aside">
        <el-menu
          :default-active="activeMenu"
          router
          class="side-menu"
        >
          <el-menu-item index="/students">
            <el-icon><User /></el-icon>
            <span>学员管理</span>
          </el-menu-item>
          <el-menu-item index="/camps">
            <el-icon><Calendar /></el-icon>
            <span>营期管理</span>
          </el-menu-item>
          <el-menu-item index="/enrollments">
            <el-icon><Document /></el-icon>
            <span>报名记录</span>
          </el-menu-item>
        </el-menu>
      </el-aside>
      <el-main class="layout-main">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const activeMenu = computed(() => route.path)
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

html, body, #app {
  height: 100%;
  width: 100%;
}

.layout-container {
  height: 100vh;
}

.layout-header {
  background: linear-gradient(135deg, #409eff 0%, #66b1ff 100%);
  color: white;
  display: flex;
  align-items: center;
  padding: 0 30px;
}

.header-title {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 22px;
  font-weight: 600;
}

.layout-aside {
  background-color: #f5f7fa;
  border-right: 1px solid #e4e7ed;
}

.side-menu {
  border-right: none;
  padding-top: 20px;
}

.layout-main {
  background-color: #f0f2f5;
  padding: 20px;
}
</style>
