<script setup>
import { RouterView } from 'vue-router'
</script>

<template>
  <div class="wrapper bg-gray-100">
    <main class="px-8 py-6">
      <RouterView />
    </main>
  </div>
</template>

<style scoped>
.wrapper {
  min-height: 100vh;
  display: flex;
  flex-flow: column nowrap;
}
main {
  flex: 1 1 auto;
  display: flex;
  flex-flow: column nowrap;
}
</style>
