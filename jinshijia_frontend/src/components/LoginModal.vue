<template>
  <el-dialog
    v-model="visible"
    title="欢迎来到今世家"
    width="400px"
    center
    destroy-on-close
  >
    <el-tabs v-model="activeTab" class="auth-tabs">
      <el-tab-pane label="登录" name="login">
        <el-form :model="loginForm" label-width="0">
          <el-form-item>
            <el-input v-model="loginForm.phone" placeholder="手机号" prefix-icon="Iphone" />
          </el-form-item>
          <el-form-item>
            <el-input v-model="loginForm.password" type="password" placeholder="密码" prefix-icon="Lock" show-password />
          </el-form-item>
          <el-button type="primary" class="full-width" @click="handleLogin" :loading="loading">登录</el-button>
        </el-form>
      </el-tab-pane>
      <el-tab-pane label="注册" name="register">
        <el-form :model="registerForm" label-width="0">
          <el-form-item>
            <el-input v-model="registerForm.phone" placeholder="手机号" prefix-icon="Iphone" />
          </el-form-item>
          <el-form-item>
            <el-input v-model="registerForm.nickname" placeholder="昵称" prefix-icon="User" />
          </el-form-item>
          <el-form-item>
            <el-input v-model="registerForm.password" type="password" placeholder="密码" prefix-icon="Lock" show-password />
          </el-form-item>
          <el-button type="primary" class="full-width" @click="handleRegister" :loading="loading">注册并登录</el-button>
        </el-form>
      </el-tab-pane>
    </el-tabs>
  </el-dialog>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { ElMessage } from 'element-plus'
import { Iphone, Lock, User } from '@element-plus/icons-vue'

const props = defineProps(['modelValue'])
const emit = defineEmits(['update:modelValue'])

const visible = computed({
  get: () => props.modelValue,
  set: (val) => emit('update:modelValue', val)
})

const activeTab = ref('login')
const loading = ref(false)
const authStore = useAuthStore()

const loginForm = ref({ phone: '', password: '' })
const registerForm = ref({ phone: '', nickname: '', password: '' })

const handleLogin = async () => {
  loading.value = true
  try {
    await authStore.login(loginForm.value.phone, loginForm.value.password)
    ElMessage.success('登录成功')
    visible.value = false
  } catch (e) {
    ElMessage.error('登录失败，请检查账号密码')
  } finally {
    loading.value = false
  }
}

const handleRegister = async () => {
  loading.value = true
  try {
    await authStore.register(registerForm.value.phone, registerForm.value.password, registerForm.value.nickname)
    ElMessage.success('注册成功')
    visible.value = false
  } catch (e) {
    ElMessage.error('注册失败，请稍后重试')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.full-width {
  width: 100%;
}
</style>
