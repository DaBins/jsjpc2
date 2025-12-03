<template>
  <div class="container section category-page">
    <div class="sidebar">
      <h3 class="filter-title">分类</h3>
      <ul class="category-list">
        <li :class="{ active: !currentCategory }" @click="changeCategory('')">全部</li>
        <li v-for="(label, key) in categories" :key="key" :class="{ active: currentCategory === key }" @click="changeCategory(key)">
          {{ label }}
        </li>
      </ul>
    </div>
    <div class="main-list" v-loading="loading">
      <div class="product-grid">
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
      <el-empty v-if="products.length === 0 && !loading" description="暂无商品" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import apiClient from '@/api/index'

const router = useRouter()
const route = useRoute()
const products = ref([])
const loading = ref(false)
const currentCategory = ref('')

const categories = {
  sofa: '沙发',
  bed: '床',
  chair: '椅榻',
  table: '桌几',
  cabinet: '柜架',
  accessory: '小居品'
}

const fetchProducts = async () => {
  loading.value = true
  try {
    const params = {}
    if (currentCategory.value) {
      params.category = currentCategory.value
    }
    if (route.query.search) {
      params.search = route.query.search
    }
    const response = await apiClient.get('/api/product/list/', { params })
    products.value = response.data.results
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
}

const changeCategory = (key) => {
  currentCategory.value = key
  router.push({ query: { category: key } })
  fetchProducts()
}

onMounted(() => {
  if (route.query.category) {
    currentCategory.value = route.query.category
  }
  fetchProducts()
})

watch(() => route.query.category, (newVal) => {
  currentCategory.value = newVal || ''
  fetchProducts()
})
</script>

<style scoped>
.category-page {
  display: flex;
  gap: 40px;
  padding-top: 40px;
}
.sidebar {
  width: 200px;
  flex-shrink: 0;
}
.filter-title {
  margin-bottom: 20px;
  font-size: 18px;
}
.category-list li {
  padding: 10px 0;
  cursor: pointer;
  color: #666;
  transition: color 0.3s;
}
.category-list li:hover, .category-list li.active {
  color: var(--el-color-primary);
  font-weight: bold;
}
.main-list {
  flex: 1;
}
.product-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 20px;
}
/* Reusing card styles from HomeView - in a real app, extract to component */
.product-card { cursor: pointer; transition: transform 0.3s; }
.product-card:hover { transform: translateY(-5px); }
.product-image { height: 220px; overflow: hidden; background: #f5f7fa; }
.product-image img { width: 100%; height: 100%; object-fit: cover; }
.product-info { padding: 15px; }
.product-name { margin: 0 0 5px; font-size: 16px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.product-material { color: #999; font-size: 12px; margin-bottom: 10px; }
.product-price { font-weight: bold; color: #2c3e50; }
.special-price { color: #e74c3c; margin-right: 10px; }
.original-price { text-decoration: line-through; color: #999; font-size: 0.9em; }
</style>
