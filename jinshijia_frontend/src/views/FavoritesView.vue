<template>
  <div class="container section favorites-page">
    <h2 class="page-title">我的收藏</h2>
    
    <div v-loading="loading">
      <div v-if="favorites.length > 0" class="product-grid">
        <el-card 
          v-for="fav in favorites" 
          :key="fav.id" 
          class="product-card" 
          :body-style="{ padding: '0px' }" 
          shadow="hover"
        >
          <div class="product-image" @click="router.push(`/product/${fav.product.id}`)">
            <img :src="fav.product.main_image || 'https://placeholder.co/300x300'" class="image" />
          </div>
          <div class="product-info">
            <h3 class="product-name" @click="router.push(`/product/${fav.product.id}`)">
              {{ fav.product.name }}
            </h3>
            <p class="product-material">{{ fav.product.material }}</p>
            <div class="product-footer">
              <div class="product-price">
                <span v-if="fav.product.special_price" class="special-price">
                  ¥{{ fav.product.special_price }}
                </span>
                <span :class="{ 'original-price': fav.product.special_price }">
                  ¥{{ fav.product.price }}
                </span>
              </div>
              <el-button 
                type="danger" 
                text 
                :icon="'Delete'" 
                @click="removeFavorite(fav.product.id)"
              >
                取消收藏
              </el-button>
            </div>
          </div>
        </el-card>
      </div>
      
      <el-empty v-else description="暂无收藏商品" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import apiClient from '@/api/index'
import { ElMessage } from 'element-plus'

const router = useRouter()
const authStore = useAuthStore()
const favorites = ref([])
const loading = ref(false)

const fetchFavorites = async () => {
  loading.value = true
  try {
    const response = await apiClient.get('/api/favorite/list/')
    favorites.value = response.data
  } catch (e) {
    console.error(e)
    ElMessage.error('加载收藏失败')
  } finally {
    loading.value = false
  }
}

const removeFavorite = async (productId) => {
  try {
    await apiClient.post('/api/favorite/remove/', { product_id: productId })
    favorites.value = favorites.value.filter(fav => fav.product.id !== productId)
    ElMessage.success('已取消收藏')
  } catch (e) {
    console.error(e)
    ElMessage.error('操作失败')
  }
}

onMounted(fetchFavorites)
</script>

<style scoped>
.favorites-page {
  padding: 40px 20px;
}
.page-title {
  text-align: center;
  margin-bottom: 40px;
  font-weight: 300;
  font-size: 28px;
}
.product-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
  gap: 30px;
}
.product-card {
  cursor: pointer;
}
.product-image {
  height: 250px;
  overflow: hidden;
  background: #f5f7fa;
  cursor: pointer;
}
.product-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.product-info {
  padding: 15px;
}
.product-name {
  margin: 0 0 5px;
  font-size: 16px;
  cursor: pointer;
  transition: color 0.3s;
}
.product-name:hover {
  color: var(--el-color-primary);
}
.product-material {
  color: #999;
  font-size: 12px;
  margin-bottom: 10px;
}
.product-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.product-price {
  font-weight: bold;
  color: #2c3e50;
}
.special-price {
  color: #e74c3c;
  margin-right: 10px;
}
.original-price {
  text-decoration: line-through;
  color: #999;
  font-size: 0.9em;
}
</style>
