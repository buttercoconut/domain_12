<template>
  <div class="health-info-card">
    <h3>{{ info.title }}</h3>
    <p>{{ info.summary }}</p>
    <a :href="info.url" target="_blank">Read more</a>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import axios from 'axios';

interface HealthInfo {
  id: number;
  title: string;
  summary: string;
  url: string;
}

const props = defineProps<{ id: number }>();
const info = ref<HealthInfo | null>(null);

onMounted(async () => {
  try {
    const res = await axios.get<HealthInfo>(`/api/health_info/${props.id}`);
    info.value = res.data;
  } catch (e) {
    console.error('Failed to fetch health info', e);
  }
});
</script>

<style scoped>
.health-info-card {
  border: 1px solid #e0e0e0;
  padding: 1rem;
  border-radius: 8px;
  margin-bottom: 1rem;
}
</style>