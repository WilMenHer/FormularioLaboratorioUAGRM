
<template>
  <div class="form-container">
    <slot></slot>
  </div>
</template>

<style scoped>
.form-container {
  max-width: 600px;            
  margin: 120px auto 80px auto; 
  padding: 2rem;
  background: #fff;            
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.15);
}
</style>
