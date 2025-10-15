<script setup>
import HeaderComp from '../components/HeaderComp.vue'
import FooterComp from '../components/FooterComp.vue'
import MainCont from '../components/MainCont.vue'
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
            <p>Formar y actualizar profesionales calificados y de alta calidad en ingeniería electromecánica, eléctrica,
              electrónica, mecánica y mecatrónica, aprovechando los avances en la ciencia y tecnología. Enseñando
              mediante el empleo de las técnicas didácticas modernas, de manera que el alumno se forme íntegramente en
              cuanto a sus conocimientos, habilidades, actitudes, aptitudes y valores, para que su desempeño profesional
              contribuya al desarrollo de la sociedad, la región.</p>
          </template>
        </Card>

        <Card class="article">
          <template #title>Visión</template>
          <template #content>
            <p>El Instituto de investigaciones electro energéticas Ingeniería Electromecánica cuenta con infraestructura
              adecuada, laboratorios con equipo moderno y suficiente y personal actualizado, cumplido, generoso,
              congruente y solidario con las necesidades sociales, en cuanto a formación de los universitarios y los
              posgraduados en Ingeniería Electromecánica, Electrónica, Mecánica, Eléctrica y Mecatrónica.</p>
            <p>En el ámbito de la extensión y de la investigación, el Instituto de Investigaciones Electro Energéticas
              Ingeniería Electromecánica contribuye a generar, difundir, preservar y aplicar conocimientos para
              desarrollar nuevas tecnologías, que se traduzcan en mejores satisfactores y condiciones de vida para la
              sociedad.</p>
          </template>
        </Card>

        <Card class="article">
          <template #title>Objetivos</template>
          <template #content>
            <p>El Instituto de investigaciones electro energéticas ingeniería Electromecánica tiene como objetivo
              asistir a los profesores y alumnos de la carrera de Ingeniería Electromecánica, Electrónica, Mecánica,
              Eléctrica y Mecatrónica. En apoyo a los programas de estudios de los mismos con tecnologías y sistemas de
              automatización industrial, equipos electrónicos, neumáticos, eléctricos y mecánicos. Incentivando,
              organizando y orientando el desarrollo de los contenidos de los Planes de Estudio, de la Investigación y
              de la extensión de los aspectos relacionados al área de estudio de las carreras.</p>
          </template>
        </Card>
      </div>

      <div class="right-cont">
        <Card class="article">
          <template #title>Detalles de La Empresa</template>
          <template #content>
            <div class="lab-element"><img src="../assets/logoPI.webp" alt="LogoPI" class="logo-lab"></div>
            <div class="lab-element"><strong>Nombre:</strong> Laboratorio de Electromecánica</div>
            <Divider />
            <div class="lab-element"><strong>Ubicación:</strong> Zona 4° anillo y avenida paragua, Av transversal 1</div>
            <Divider />
            <div class="lab-element"><strong>Contacto:</strong> +591 61522277</div>
            <Divider />
            <div class="lab-element"><strong>Correo:</strong> Lab.ing.electromecanica@gmail.com</div>
             <Divider />
            <div class="lab-element">
              <h3>Responsable General</h3>
              <p>Ms. C. Lucio Ronald Lino Cuellar</p>
              <strong>Responsable Lab. Ing. Electronica</strong>
              <p>Ing. Arquimides Zurco Limachi</p>
              <strong>Responsable Lab. Ing. Electrica</strong>
              <p>Ing. Max Salazar</p>
            </div>
          </template>
        </Card>
      </div>

    </div>
  </MainCont>

  <FooterComp />
</template>

<style scoped>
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
