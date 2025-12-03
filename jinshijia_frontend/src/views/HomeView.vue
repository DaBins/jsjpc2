<template>
  <div class="home">
    <el-carousel height="500px" class="banner">
      <el-carousel-item v-for="item in 3" :key="item">
        <div class="banner-item" :style="{ backgroundColor: item % 2 ? '#eef1f5' : '#dce2e9' }">
          <h1>现代简约 · 舒适生活</h1>
        </div>
      </el-carousel-item>
    </el-carousel>

    <div class="container section">
      <h2 class="section-title">热门推荐</h2>
      <div class="product-grid" v-loading="loading">
        <el-card v-for="product in products" :key="product.id" class="product-card" :body-style="{ padding: '0px' }" shadow="hover" @click="router.push(`/product/${product.id}`)">
          <div class="product-image">
            <img :src="product.main_image || 'https://placeholder.co/300x300'" class="image" />
          </div>
          <div class="product-info">
            <h3 class="product-name">{{ product.name }}</h3>
            <p class="product-material">{{ product.material }}</p>
            <div class="product-price">
              <span v-if="product.special_price" class="special-price">¥{{ product.special_price }}</span>
              <span :class="{ 'original-price': product.special_price }">¥{{ product.price }}</span>
            </div>
          </div>
        </el-card>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import apiClient from '@/api/index'

const router = useRouter()
const products = ref([])
const loading = ref(false)

const fetchProducts = async () => {
  loading.value = true
  try {
    const response = await apiClient.get('/api/product/list/')
    products.value = response.data.results
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
}

onMounted(fetchProducts)
</script>

<style scoped>
.banner-item {
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #2c3e50;
  font-size: 2em;
}
.section {
  padding: 60px 20px;
}
.section-title {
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
  transition: transform 0.3s;
}
.product-card:hover {
  transform: translateY(-5px);
}
.product-image {
  height: 250px;
  overflow: hidden;
  background: #f5f7fa;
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
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.product-material {
  color: #999;
  font-size: 12px;
  margin-bottom: 10px;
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
