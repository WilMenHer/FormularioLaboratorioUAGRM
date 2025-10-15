<script setup>
import { reactive, ref } from "vue"
import { useLoanStore } from "../stores/loanStore"
import InputText from "primevue/inputtext"
import Calendar from "primevue/calendar"
import Button from "primevue/button"
import Card from "primevue/card"
import HeaderComp from "../components/HeaderComp.vue"
import FooterComp from "../components/FooterComp.vue"
import DataTable from "primevue/datatable"
import Column from "primevue/column"
import Dropdown from "primevue/dropdown"
import { useToast } from "primevue"

const toast = useToast()
const loanStore = useLoanStore()

const laboratorioOpciones = ref([
  { name: "Lab. Electrónica", code: "ELN"},
  { name: "Lab. Automatización", code: "AUT"},
  { name: "Lab. Eléctrica", code: "ELT"},
  { name: "Lab. Mecánica", code: "MEC"},
  { name: "Lab. Refrigeración", code: "ELN"},
  { name: "Lab. Electromecánica", code: "ELM"}
])

const formData = reactive({
  encargado: "",
  alumno: "",
  carrera: "",
  materia: "",
  registro: "",
  carnet: "",
  fecha: null,
  horaEntrega: null,
  horaRecepcion: null,
  laboratorioOrigen: null,
  equipos: [{ equipo: "", numero: "", codigo: "" }]
})

const addEquipo = () => {
  formData.equipos.push({ equipo: "", numero: "", codigo: "" })
}

const removeEquipo = (index) => {
  formData.equipos.splice(index, 1)
}

const handleSubmit = async () => {
  if (
    !formData.encargado ||
    !formData.alumno ||
    !formData.carrera ||
    !formData.materia ||
    !formData.registro ||
    !formData.carnet ||
    !formData.fecha ||
    !formData.laboratorioOrigen ||
    !formData.horaEntrega
  ) {
    toast.add({
      severity: 'warn',
      summary: 'Campos incompletos',
      detail: 'Por favor, complete todos los campos obligatorios.',
      life: 4000
    })
    return;
  }

  const equiposLlenos = formData.equipos.filter(
    (eq) => eq.equipo || eq.numero || eq.codigo
  );

  const dataToSend = {
    encargado: formData.encargado,
    alumno: formData.alumno,
    carrera: formData.carrera,
    materia: formData.materia,
    registro: formData.registro,
    carnet: formData.carnet,
    laboratorio: formData.laboratorioOrigen,
    fecha: formData.fecha,
    horaEntrega: formData.horaEntrega,
    horaRecepcion: null,
    equipos: equiposLlenos,
  }

  try {
    const saved = await loanStore.addLoan(dataToSend);
    toast.add ({
      severity: 'success',
      summary: 'Solicitud registrada',
      detail: 'Se registro la solicitud correctamente',
      life: 3000
    })
  } catch (err) {
    console.error(err);
    toast.add ({
      severity: 'error',
      summary: 'Error',
      detail: 'No se pudo registrar.',
      life: 4000
    })

  }
};

</script>

<template>
  <HeaderComp />
  <Toast/>
  <div class="form-container">
    <Card>
      <template #title>
        <div class="title-section">
          <i class="pi pi-clipboard text-primary" style="font-size: 1.5rem"></i>
          <span>Solicitud de Préstamo</span>
        </div>
      </template>

      <template #content>
        <form @submit.prevent="handleSubmit" class="formulario">

          <h3 class="section-title">Datos del solicitante</h3>
          <div class="campo">
            <label for="encargado">Nombre del encargado</label>
            <InputText id="encargado" v-model="formData.encargado" />
          </div>

          <div class="campo">
            <label for="alumno">Nombre del alumno</label>
            <InputText id="alumno" v-model="formData.alumno" />
          </div>

          <div class="fila">
            <div class="campo mitad">
              <label for="carrera">Carrera</label>
              <InputText id="carrera" v-model="formData.carrera" />
            </div>
            <div class="campo mitad">
              <label for="materia">Materia</label>
              <InputText id="materia" v-model="formData.materia" />
            </div>
          </div>

          <div class="fila">
            <div class="campo mitad">
              <label for="registro">Registro</label>
              <InputText id="registro" v-model="formData.registro" />
            </div>
            <div class="campo mitad">
              <label for="carnet">Carnet</label>
              <InputText id="carnet" v-model="formData.carnet" />
            </div>
          </div>


          <h3 class="section-title">Datos del préstamo</h3>
          <div class="campo">
            <label for="fecha">Fecha</label>
            <Calendar id="fecha" v-model="formData.fecha" dateFormat="dd/mm/yy" showIcon />
          </div>

          <div class="fila">
            <div class="campo mitad"> 
              <label for="horaEntrega">Hora de Entrega</label>
              <Calendar id="horaEntrega" v-model="formData.horaEntrega" timeOnly hourFormat="24" />
            </div>

            <div class="campo mitad">
              <label for="laboratorio">Laboratorio</label>
              <Dropdown 
              id="laboratorio"
              v-model="formData.laboratorioOrigen"
              :options="laboratorioOpciones"
              optionLabel="name"
              placeholder="Seleccione un laboratorio"
              />
            </div>
          </div>


          <h3 class="section-title">Equipos</h3>
          <DataTable :value="formData.equipos" responsiveLayout="scroll" class="tabla-equipos">
            <Column field="equipo" header="Equipo">
              <template #body="slotProps">
                <InputText v-model="slotProps.data.equipo" placeholder="Ej. Multímetro" />
              </template>
            </Column>
            <Column field="numero" header="N°">
              <template #body="slotProps">
                <InputText v-model="slotProps.data.numero" placeholder="Ej. 01" />
              </template>
            </Column>
            <Column field="codigo" header="Código">
              <template #body="slotProps">
                <InputText v-model="slotProps.data.codigo" placeholder="Ej. 023" />
              </template>
            </Column>
            <Column header="Acciones" style="text-align: center;">
              <template #body="slotProps">
                <Button
                  icon="pi pi-trash"
                  severity="danger"
                  size="small"
                  rounded
                  text
                  @click="removeEquipo(slotProps.index)"
                />
              </template>
            </Column>
          </DataTable>

          <div class="botones-equipos">
            <Button label="Agregar Equipo" icon="pi pi-plus" severity="success" outlined @click="addEquipo" />
          </div>

          <div class="acciones">
            <Button type="submit" label="Guardar Solicitud" icon="pi pi-check" />
          </div>
        </form>
      </template>
    </Card>
  </div>

  <FooterComp />
</template>

<style scoped>
.form-container {
  max-width: 950px;
  margin: 120px auto;
  background: #ffffff;
  padding: 2.5rem 3rem;
  border-radius: 14px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}

.title-section {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  font-size: 1.4rem;
  font-weight: 600;
  color: #00796b;
}

.section-title {
  margin-top: 1.8rem;
  margin-bottom: 0.8rem;
  font-weight: 700;
  color: #004d40;
  border-left: 4px solid #009688;
  padding-left: 8px;
}

.formulario {
  display: flex;
  flex-direction: column;
  gap: 1.2rem;
}

.campo {
  display: flex;
  flex-direction: column;
}

.campo label {
  font-weight: 600;
  margin-bottom: 0.3rem;
  color: #2c3e50;
}

.p-inputtext,
.p-calendar {
  width: 100%;
  border-radius: 8px;
  padding: 0.6rem;
}

.fila {
  display: flex;
  gap: 1.2rem;
}

.mitad {
  flex: 1;
}

.tabla-equipos {
  margin-top: 0.5rem;
  border-radius: 10px;
  overflow: hidden;
}

.botones-equipos {
  text-align: left;
  margin-top: 0.8rem;
}

.acciones {
  text-align: right;
  margin-top: 1.8rem;
}
</style>
