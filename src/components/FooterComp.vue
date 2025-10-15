<script setup>
import Divider from "primevue/divider";
</script>

<template>
  <footer class="footerComp">
    <Divider />
    <div class="footer-content">
      <h1 class="footer-text">
        Universidad Autónoma Gabriel René Moreno
      </h1>
    </div>
  </footer>
</template>

<style scoped>
.footerComp {
  background-color: #0d9488;
  color: white;
  padding: 2.5px;
  position: fixed;
  bottom: 0;
  width: 100%;
  font-size: small;
  z-index: 100;
}

.footer-content {
  display: flex;
  justify-content: center;
  align-items: center;
}

.footer-text {
  margin: 0;
  font-weight: 400;
  text-align: center;
}
</style>
