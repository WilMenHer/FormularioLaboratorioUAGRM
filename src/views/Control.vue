<script setup>
import { useLoanStore } from "../stores/loanStore"
import DataTable from "primevue/datatable"
import Column from "primevue/column"
import Button from "primevue/button"
import HeaderComp from "../components/HeaderComp.vue"
import FooterComp from "../components/FooterComp.vue"
import { onMounted } from "vue";

const loanStore = useLoanStore()

onMounted(() => {
    loanStore.fetchLoans(); 
});

const toggleHistory = async () => {
    await loanStore.toggleHistoryMode();
};

const recibir = async (id) => {
    try {
        await loanStore.markReception(id);
        alert("Recepción registrada con éxito.");
    } catch (err) {
        alert("Error al registrar recepción");
    }
};

const remove = (id) => {
    loanStore.removeLoan(id)
}

const formatDate = (date) => {
    if (!date) return "-"
    try {
        return new Intl.DateTimeFormat("es-BO", { day: "2-digit", month: "2-digit", year: "numeric" }).format(new Date(date))
    } catch {
        return "-"
    }
}

const formatTime = (time) => {
    if (!time || time === "-") return "-";
    if (/^\d{2}:\d{2}(:\d{2})?$/.test(time)) return time;
    try {
        return new Intl.DateTimeFormat("es-BO", {
            hour: "2-digit",
            minute: "2-digit",
            hour12: true
        }).format(new Date(time));
    } catch {
        return time;
    }
};
</script>

<template>
    <HeaderComp />
    <div class="loan-list">
        <h2>Lista de Solicitudes</h2>

        <DataTable :value="loanStore.loans || []" paginator rows="5" responsiveLayout="scroll">
            <Column field="encargado" header="Encargado" />
            <Column field="alumno" header="Alumno" />
            <Column field="carrera" header="Carrera" />
            <Column field="materia" header="Materia" />
            <Column field="registro" header="Registro" />
            <Column field="carnet" header="Carnet" />
            <Column header="Laboratorio" style="width: 12%">
                <template #body="slotProps">
                    {{ slotProps.data.laboratorio ? slotProps.data.laboratorio.name : 'N/A' }}
                </template>
            </Column> 
            <Column field="fecha" header="Fecha">
                <template #body="slotProps">{{ formatDate(slotProps.data.fecha) }}</template>
            </Column>

            <Column field="horaEntrega" header="Hora Entrega">
                <template #body="slotProps">{{ formatTime(slotProps.data.horaEntrega) }}</template>
            </Column>

            <Column field="horaRecepcion" header="Hora Recepción">
                <template #body="slotProps">{{ formatTime(slotProps.data.horaRecepcion) }}</template>
            </Column>

            <Column header="Equipos">
                <template #body="slotProps">
                    <ul v-if="slotProps.data.equipos && slotProps.data.equipos.length" class="equipos-list">
                        <li v-for="(eq, index) in slotProps.data.equipos" :key="index">
                            {{ eq.equipo }}<span v-if="eq.numero"> - Nº {{ eq.numero }}</span><span v-if="eq.codigo"> - Código: {{ eq.codigo }}</span>
                        </li>
                    </ul>
                    <span v-else>Sin equipos</span>
                </template>
            </Column>

            <Column header="Acciones" bodyClass="p-text-center">
                <template #body="slotProps">
                    <div class="flex gap-2 justify-center">
                        <Button 
                            v-if="!slotProps.data.horaRecepcion || slotProps.data.horaRecepcion === '-'" 
                            label="Recibir" 
                            icon="pi pi-clock" 
                            severity="success" 
                            size="small"
                            @click="recibir(slotProps.data.id)" 
                        />
                        </div>
                </template>
            </Column>
            
            <template #footer>
                <div class="paginator-controls">
                    <Button
                        :label="loanStore.isHistoryMode ? 'Ocultar historial (Préstamos Activos)' : 'Ver historial completo'"
                        icon="pi pi-history"
                        severity="secondary"
                        outlined
                        size="small"
                        @click="toggleHistory"
                    />
                </div>
            </template>
        </DataTable>
    </div>
    <FooterComp />
</template>

<style scoped>
.loan-list {
    max-width: 1100px;
    margin: 120px auto;
    background: #f8f9fa;
    padding: 1rem 2rem;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.loan-list h2 {
    margin-bottom: 1.5rem;
    font-size: 1.5rem;
    color: #1b1b1b;
    font-weight: bold;
}

.equipos-list {
    padding: 0;
    margin: 0;
    list-style: none;
}

.equipos-list li {
    margin: 0.25rem 0;
    line-height: 1.4;
}

.p-datatable-footer {
    display: flex;
    justify-content: flex-start;
    padding: 0.5rem 0;
}
</style>