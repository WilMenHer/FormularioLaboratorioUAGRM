import { defineStore } from "pinia";
import { ref } from "vue";
import { registrarPrestamo, api } from "../services/api";
import { useToast } from "primevue/usetoast"; 

export const useLoanStore = defineStore("loanStore", () => {
    const loans = ref([]); 
    const historicalLoans = ref([]); 
    const isHistoryMode = ref(false); 
    const toast = useToast(); 

    // FUNCIONES DE CARGA

    const fetchLoans = async () => {
        try {
            const res = await api.get("/prestamos/activos");
            loans.value = res.data || [];
        } catch (err) {
            console.error("Error fetchLoans:", err);
        }
    };
    
    const fetchHistoricalLoans = async () => {
        try {
            const res = await api.get("/prestamos/historial"); 
            historicalLoans.value = res.data || []; 
            loans.value = historicalLoans.value;
        } catch (err) {
            console.error("Error fetchHistoricalLoans:", err);
        }
    };

    const toggleHistoryMode = async () => {

    const toggleHistoryMode = async () => {
        if (!isHistoryMode.value) {
            await fetchHistoricalLoans();
        } else {
            await fetchLoans();
        }
        
        isHistoryMode.value = !isHistoryMode.value;
    };
        if (!isHistoryMode.value) {
            if (historicalLoans.value.length === 0) {
                await fetchHistoricalLoans();
            } else {
                loans.value = historicalLoans.value;
            }
        } else {
            await fetchLoans();
        }
        isHistoryMode.value = !isHistoryMode.value;
    };
    
    // FUNCIONES

    const addLoan = async (loan) => {
        try {
            const res = await registrarPrestamo(loan);
            const saved = res.data || { ...loan };
            if (!isHistoryMode.value) {
                loans.value.push(saved);
            }
            historicalLoans.value.push(saved); 
            return saved;
        } catch (err) {
            toast.add({ severity: 'error', summary: 'ERROR', detail: 'No guardado', life: 4000 });
        }
    };

    const markReception = async (loanId) => {
        try {
            const res = await api.post("/prestamos/return", { id: loanId });
            const updated = res.data;
            updated.horaRecepcion = updated.horaRecepcion || ""; 
            let idx = loans.value.findIndex((l) => l.id === loanId);
            if (idx !== -1) {
                loans.value[idx] = updated;
            }
            let histIdx = historicalLoans.value.findIndex((l) => l.id === loanId);
            if (histIdx !== -1) {
                historicalLoans.value[histIdx] = updated;
            }
            if (!isHistoryMode.value) {
                loans.value = loans.value.filter(l => l.id !== loanId);
            }
            
            return updated;
        } catch (err) {
            console.error("Error markReception:", err);
            throw err;
        }
    };

    const clearAllLoans = () => {
        loans.value = [];
    };

    const removeLoan = async (id) => {
        try {
            loans.value = loans.value.filter((l) => l.id !== id);
        } catch (err) {
            console.error("Error removeLoan:", err);
        }
    };

    return { 
        loans, 
        isHistoryMode,
        fetchLoans, 
        addLoan, 
        markReception, 
        removeLoan, 
        clearAllLoans,
        toggleHistoryMode 
    };
});
