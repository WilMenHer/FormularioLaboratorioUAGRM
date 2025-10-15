<script setup>
</script>

<template>
  <div class="main-container">
    <main class="main-body">
      <slot></slot>
    </main>
  </div>
</template>

<style scoped>
.main-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem;
  box-sizing: border-box;
  display: block;
}

.main-body {
  margin-top: 100px;
  margin-bottom: 80px;
  width: 100%;
  box-sizing: border-box;
}
@media (max-width: 1200px) {
  .main-container {
    padding: 1rem;
  }
  .main-body {
    margin-top: 80px;
  }
}
</style>
