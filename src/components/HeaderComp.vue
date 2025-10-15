<script setup>
import Menubar from 'primevue/menubar'

const items = [
  {
    label: 'Home',
    to: '/'
  },
  {
    label: 'Solicitud de Equipos',
    to: '/Solicitud'
  },
  {
    label: 'Control de Equipos',
    to: '/Control'
  },
  {
    label: 'IIDEA',
    to: '/Blog'
  }
]
</script>

<template>
  <header class="HeaderComp">
    <div class="title">
      <h1>Laboratorio de electromecánica</h1>
    </div>

    <Menubar :model="items">
      <template #item="{ item }">
        <router-link class="p-menuitem-link" :to="item.to">
          <span class="p-menuitem-text">{{ item.label }}</span>
        </router-link>
      </template>
    </Menubar>
  </header>
</template>

<style scoped>
.HeaderComp {
  background-color: #0d9488;
  color: white;
  padding: 10px;
  position: fixed;
  top: 0;
  width: 100%;
  z-index: 1000;
}

.HeaderComp h1 {
  text-align: center;
  margin: 0 0 10px 0;
  font-size: 1.5rem;
}

.p-menubar {
  background: transparent;
  border: none;
  justify-content: center;
}

.p-menuitem-link {
  color: white;
  text-decoration: none;
}

.p-menuitem-link:hover {
  text-decoration: underline;
}
</style>
