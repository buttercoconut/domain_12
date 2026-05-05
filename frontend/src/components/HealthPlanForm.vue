<template>
  <form @submit.prevent="submitPlan">
    <div>
      <label for="goal">Health Goal</label>
      <input id="goal" v-model="form.goal" required />
    </div>
    <div>
      <label for="weight">Current Weight (kg)</label>
      <input id="weight" type="number" v-model.number="form.weight" required />
    </div>
    <div>
      <label for="height">Height (cm)</label>
      <input id="height" type="number" v-model.number="form.height" required />
    </div>
    <button type="submit">Generate Plan</button>
  </form>
  <div v-if="plan">
    <h3>Your Personalized Plan</h3>
    <pre>{{ plan }}</pre>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import axios from 'axios';

interface PlanForm {
  goal: string;
  weight: number;
  height: number;
}

const form = ref<PlanForm>({ goal: '', weight: 0, height: 0 });
const plan = ref<string | null>(null);

const submitPlan = async () => {
  try {
    const res = await axios.post('/api/health_plan/generate', form.value);
    plan.value = JSON.stringify(res.data, null, 2);
  } catch (e) {
    console.error('Plan generation failed', e);
  }
};
</script>

<style scoped>
form > div {
  margin-bottom: 0.5rem;
}
label {
  display: block;
  margin-bottom: 0.25rem;
}
input {
  width: 100%;
  padding: 0.5rem;
  margin-bottom: 0.5rem;
}
button {
  padding: 0.5rem 1rem;
}
</style>