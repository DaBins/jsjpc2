<template>
  <div class="layout">
    <el-header class="header">
      <div class="container header-content">
        <div class="logo">
          <router-link to="/">今世家</router-link>
        </div>
        <el-menu mode="horizontal" :router="true" :ellipsis="false" class="nav-menu">
          <el-menu-item index="/">首页</el-menu-item>
          <el-menu-item index="/category">分类</el-menu-item>
          <el-menu-item index="/favorites">收藏</el-menu-item>
          <el-menu-item index="/profile">会员</el-menu-item>
        </el-menu>
        <div class="search-box">
          <el-input
            v-model="searchQuery"
            placeholder="搜索商品"
            :prefix-icon="'Search'"
            @keyup.enter="handleSearch"
            clearable
          />
        </div>
        <div class="user-actions">
          <template v-if="authStore.isAuthenticated">
            <el-dropdown>
              <span class="el-dropdown-link">
                {{ authStore.user?.nickname || authStore.user?.phone }}
                <el-icon class="el-icon--right"><arrow-down /></el-icon>
              </span>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item @click="router.push('/profile')">个人中心</el-dropdown-item>
                  <el-dropdown-item @click="handleLogout">退出登录</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </template>
          <template v-else>
            <el-button type="text" @click="showLogin = true">登录 / 注册</el-button>
          </template>
        </div>
      </div>
    </el-header>

    <el-main class="main-content">
      <router-view />
    </el-main>

    <el-footer class="footer">
      <div class="container">
        <p>&copy; 2023 今世家进口家居网. All rights reserved.</p>
      </div>
    </el-footer>

    <LoginModal v-model="showLogin" />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { ArrowDown } from '@element-plus/icons-vue'
import LoginModal from '@/components/LoginModal.vue'

const router = useRouter()
const authStore = useAuthStore()
const showLogin = ref(false)
const searchQuery = ref('')

const handleLogout = () => {
  authStore.logout()
  router.push('/')
}

const handleSearch = () => {
  if (searchQuery.value.trim()) {
    router.push({ path: '/category', query: { search: searchQuery.value } })
  }
}
</script>

<style scoped>
.header {
  background: white;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
  position: sticky;
  top: 0;
  z-index: 100;
}
.header-content {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 60px;
}
.logo {
  font-size: 24px;
  font-weight: bold;
  color: var(--el-color-primary);
}
.nav-menu {
  border-bottom: none;
  flex: 1;
  justify-content: center;
}
.search-box {
  width: 200px;
  margin: 0 20px;
}
.footer {
  background: #2c3e50;
  color: white;
  text-align: center;
  padding: 40px 0;
  margin-top: 60px;
}
</style>
