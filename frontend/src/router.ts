<template>
  <router-view />
</template>

<script setup lang="ts">
import { createRouter, createWebHistory } from 'vue-router';
import HealthInfoView from '@/views/HealthInfoView.vue';
import HealthPlanView from '@/views/HealthPlanView.vue';

const routes = [
  { path: '/', component: HealthInfoView },
  { path: '/plan', component: HealthPlanView },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
</script>

<style>
/* Global styles */
body {
  font-family: Arial, sans-serif;
  margin: 0;
  padding: 0;
}
</style>