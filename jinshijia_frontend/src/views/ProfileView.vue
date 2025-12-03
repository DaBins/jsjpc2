<template>
  <div class="container section profile-page">
    <el-card class="profile-card">
      <template #header>
        <div class="card-header">
          <h2>会员中心</h2>
        </div>
      </template>
      
      <div class="profile-content">
        <el-descriptions :column="1" border>
          <el-descriptions-item label="手机号">
            {{ authStore.user?.phone }}
          </el-descriptions-item>
          <el-descriptions-item label="昵称">
            {{ authStore.user?.nickname || '未设置' }}
          </el-descriptions-item>
          <el-descriptions-item label="注册时间">
            {{ formatDate(authStore.user?.created_at) }}
          </el-descriptions-item>
        </el-descriptions>

        <div class="actions">
          <el-button type="primary" @click="router.push('/favorites')">
            查看我的收藏
          </el-button>
          <el-button @click="handleLogout">退出登录</el-button>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const formatDate = (dateString) => {
  if (!dateString) return '-'
  return new Date(dateString).toLocaleDateString('zh-CN')
}

const handleLogout = () => {
  authStore.logout()
  router.push('/')
}

onMounted(async () => {
  if (!authStore.user) {
    await authStore.fetchProfile()
  }
})
</script>

<style scoped>
.profile-page {
  padding: 40px 20px;
  display: flex;
  justify-content: center;
}
.profile-card {
  width: 100%;
  max-width: 600px;
}
.card-header h2 {
  margin: 0;
  font-weight: 300;
}
.profile-content {
  padding: 20px 0;
}
.actions {
  margin-top: 30px;
  display: flex;
  gap: 10px;
  justify-content: center;
}
</style>
