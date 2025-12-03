<template>
  <div class="container section product-detail" v-loading="loading">
    <div v-if="product" class="detail-content">
      <div class="image-gallery">
        <el-carousel height="400px" indicator-position="outside">
          <el-carousel-item v-for="image in product.images" :key="image.id">
            <img :src="image.image" class="gallery-image" />
          </el-carousel-item>
        </el-carousel>
      </div>
      
      <div class="product-details">
        <h1 class="product-title">{{ product.name }}</h1>
        
        <div class="price-section">
          <div v-if="product.special_price" class="price-row">
            <span class="label">特价:</span>
            <span class="special-price">¥{{ product.special_price }}</span>
          </div>
          <div class="price-row">
            <span class="label">{{ product.special_price ? '原价:' : '价格:' }}</span>
            <span :class="{ 'original-price': product.special_price, 'current-price': !product.special_price }">
              ¥{{ product.price }}
            </span>
          </div>
        </div>

        <el-divider />

        <div class="info-section">
          <div class="info-item" v-if="product.code">
            <span class="info-label">商品编号:</span>
            <span>{{ product.code }}</span>
          </div>
          <div class="info-item" v-if="product.silver_code">
            <span class="info-label">银豹编码:</span>
            <span>{{ product.silver_code }}</span>
          </div>
          <div class="info-item" v-if="product.brand">
            <span class="info-label">品牌:</span>
            <span>{{ product.brand }}</span>
          </div>
          <div class="info-item" v-if="product.material">
            <span class="info-label">材质:</span>
            <span>{{ product.material }}</span>
          </div>
          <div class="info-item" v-if="product.grade">
            <span class="info-label">等级:</span>
            <span>{{ product.grade }}</span>
          </div>
          <div class="info-item" v-if="product.model">
            <span class="info-label">型号:</span>
            <span>{{ product.model }}</span>
          </div>
          <div class="info-item">
            <span class="info-label">分类:</span>
            <span>{{ getCategoryLabel(product.category) }}</span>
          </div>
        </div>

        <el-divider />

        <div class="actions">
          <el-button 
            type="primary" 
            size="large" 
            :icon="isFavorited ? 'StarFilled' : 'Star'"
            @click="handleFavorite"
            :loading="favoriteLoading"
          >
            {{ isFavorited ? '已收藏' : '收藏商品' }}
          </el-button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import apiClient from '@/api/index'
import { ElMessage } from 'element-plus'

const route = useRoute()
const authStore = useAuthStore()
const product = ref(null)
const loading = ref(false)
const favoriteLoading = ref(false)
const isFavorited = ref(false)

const categories = {
  sofa: '沙发',
  bed: '床',
  chair: '椅榻',
  table: '桌几',
  cabinet: '柜架',
  accessory: '小居品'
}

const getCategoryLabel = (key) => categories[key] || key

const fetchProduct = async () => {
  loading.value = true
  try {
    const response = await apiClient.get(`/api/product/${route.params.id}/`)
    product.value = response.data
    await checkFavoriteStatus()
  } catch (e) {
    console.error(e)
    ElMessage.error('商品加载失败')
  } finally {
    loading.value = false
  }
}

const checkFavoriteStatus = async () => {
  if (!authStore.isAuthenticated) return
  try {
    const response = await apiClient.get('/api/favorite/list/')
    isFavorited.value = response.data.some(fav => fav.product.id === product.value.id)
  } catch (e) {
    console.error(e)
  }
}

const handleFavorite = async () => {
  if (!authStore.isAuthenticated) {
    ElMessage.warning('请先登录')
    return
  }

  favoriteLoading.value = true
  try {
    if (isFavorited.value) {
      await apiClient.post('/api/favorite/remove/', { product_id: product.value.id })
      isFavorited.value = false
      ElMessage.success('已取消收藏')
    } else {
      await apiClient.post('/api/favorite/add/', { product_id: product.value.id })
      isFavorited.value = true
      ElMessage.success('收藏成功')
    }
  } catch (e) {
    console.error(e)
    ElMessage.error('操作失败')
  } finally {
    favoriteLoading.value = false
  }
}

onMounted(fetchProduct)
</script>

<style scoped>
.product-detail {
  padding: 40px 20px;
}
.detail-content {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 60px;
}
.image-gallery {
  background: #f5f7fa;
  border-radius: 8px;
  overflow: hidden;
}
.gallery-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.product-details {
  padding: 20px 0;
}
.product-title {
  font-size: 28px;
  font-weight: 300;
  margin-bottom: 30px;
}
.price-section {
  margin-bottom: 20px;
}
.price-row {
  margin-bottom: 10px;
  font-size: 18px;
}
.label {
  color: #666;
  margin-right: 10px;
}
.special-price {
  color: #e74c3c;
  font-size: 32px;
  font-weight: bold;
}
.current-price {
  color: #2c3e50;
  font-size: 28px;
  font-weight: bold;
}
.original-price {
  text-decoration: line-through;
  color: #999;
  font-size: 18px;
}
.info-section {
  margin: 20px 0;
}
.info-item {
  padding: 12px 0;
  border-bottom: 1px solid #eee;
  display: flex;
}
.info-label {
  color: #666;
  width: 100px;
  flex-shrink: 0;
}
.actions {
  margin-top: 30px;
}
</style>
