<script setup>
import HeaderComp from '../components/HeaderComp.vue';
import FooterComp from '../components/FooterComp.vue';
import MainCont from '../components/MainCont.vue';
import Card from 'primevue/card'
</script>

<template>
  <HeaderComp />

  <MainCont>
    <div class="main-cont">
      <div class="left-cont">
        <Card class="article">
          <template #title>Misión</template>
          <template #content>
            <p>Crear un espacio de investigación avanzada en electrónica aplicada que promueva la innovacion tecnológica en Bolivia y que fortalezca la colaboración interdisciplinaria, impulsando el desarrollo de proyectos electrónicos relevante para el contexto nacional.</p>
          </template>
        </Card>

        <Card class="article">
          <template #title>Visión</template>
          <template #content>
            <p>Nuestra visión es convertirnos en el mayor centro de investigación en electrónica aplicada.</p>
          </template>
        </Card>

        <Card class="article">
          <template #title>Justificación</template>
          <template #content>
            <p>La creación del Instituto de Investigación y Desarrollo en Electrónica Aplicada (IIDEA) responde a la necesidad urgente de impulsar la investigación tecnológica en Bolivia, un país que tradicionalmente es receptor de quejas en lugar de generador de ellas.</p>
          </template>
        </Card>
      </div>

      <div class="right-cont">
        <Card class="article">
          <template #title>Detalles del Instituto</template>
          <template #content>
            <div class="lab-element"><img src="../assets/iidealogo1.webp" alt="LogoPI" class="logo-lab"></div>
            <div class="lab-element"><strong>Nombre:</strong> Instituto de Investigacion y Desarrollo en Electrónica Aplicada</div>
            <Divider />
            <div class="lab-element"><strong>Ubicación:</strong> Zona 4° anillo y avenida paragua, Av transversal 1</div>
            <Divider />
            <div class="lab-element"><strong>Contacto:</strong> +591 71060734</div>
            <Divider />
            <div class="lab-element"><strong>Correo:</strong> laboratorioiidea@gmail.com</div>
             <Divider />
          </template>
        </Card>
      </div>

    </div>
  </MainCont>

  <FooterComp />
</template>

<style>
.main-cont {
  display: flex;
  gap: 20px;
  padding: 20px;
}
.left-cont {
  flex: 2;
  display: flex;
  flex-direction: column;
  gap: 20px;
}
.right-cont {
  flex:1;
}
.lab-element {
  padding: 16px;
  margin:10px;
  color: inherit;
}
.article p {
  margin: 10px;
  padding-bottom: 20px;
}
.logo-lab {
  max-width: 100%;
  height: auto;
  display: block;
  margin: 0 auto;
  padding-bottom: 20px;

}
</style>